"""
Gemini Tool: Create Itinerary from JSONL

This tool creates a comprehensive travel itinerary from a JSONL file.
It reads place information, calculates routes between locations, and generates
a complete itinerary JSON with routes, places, and schedules.
"""

import os
import json
import requests
from typing import Dict, Any, List, Optional
from datetime import datetime, timedelta
from collections import defaultdict


def create_itinerary_from_jsonl(
    jsonl_file_path: str,
    travel_mode: str = "DRIVE",
    api_key: Optional[str] = None
) -> Dict[str, Any]:
    """
    JSONL 파일에서 여행 일정을 생성하고 경로를 계산합니다.

    JSONL 파일에는 각 줄마다 다음 정보가 포함되어야 합니다:
    - latitude: 장소의 위도
    - longitude: 장소의 경도
    - place_name: 장소 이름
    - visit_date: 방문 날짜 (YYYY-MM-DD 형식)
    - visit_time: 방문 시간 (HH:MM 형식, 24시간제)
    - duration_minutes: 해당 장소에서 머무는 시간 (분)
    - activity: 해당 장소에서 할 일

    Args:
        jsonl_file_path (str): JSONL 파일 경로
        travel_mode (str): 이동 방식 (DRIVE, WALK, BICYCLE, TRANSIT)
        api_key (Optional[str]): Google Routes API 키

    Returns:
        Dict[str, Any]: 일정 정보를 포함하는 딕셔너리
            {
                "status": "success" or "error",
                "itinerary": {
                    "travel_mode": str,
                    "days": [
                        {
                            "date": str,
                            "places": [
                                {
                                    "place_name": str,
                                    "location": {"lat": float, "lng": float},
                                    "visit_time": str,
                                    "duration_minutes": int,
                                    "activity": str,
                                    "marker_icon": str
                                },
                                ...
                            ],
                            "routes": [
                                {
                                    "from_place": str,
                                    "to_place": str,
                                    "encoded_polyline": str,
                                    "distance_meters": int,
                                    "duration_seconds": int,
                                    "start_location": {"lat": float, "lng": float},
                                    "end_location": {"lat": float, "lng": float}
                                },
                                ...
                            ],
                            "total_distance_km": float,
                            "total_duration_minutes": int
                        },
                        ...
                    ],
                    "total_places": int,
                    "total_days": int
                },
                "error": Optional[str]
            }

    Example JSONL format:
        {"latitude": 37.5665, "longitude": 126.9780, "place_name": "Seoul City Hall", "visit_date": "2025-01-15", "visit_time": "09:00", "duration_minutes": 30, "activity": "Visit and take photos"}
        {"latitude": 37.5511, "longitude": 126.9882, "place_name": "N Seoul Tower", "visit_date": "2025-01-15", "visit_time": "10:00", "duration_minutes": 120, "activity": "Sightseeing and lunch"}
    """
    # API 키 가져오기
    if api_key is None:
        api_key = os.getenv("GOOGLE_MAPS_API_KEY")

    if not api_key:
        return {
            "status": "error",
            "error": "API key is required. Set GOOGLE_MAPS_API_KEY environment variable or pass api_key parameter."
        }

    # JSONL 파일 읽기
    try:
        with open(jsonl_file_path, 'r', encoding='utf-8') as f:
            places_data = [json.loads(line.strip()) for line in f if line.strip()]
    except FileNotFoundError:
        return {
            "status": "error",
            "error": f"File not found: {jsonl_file_path}"
        }
    except json.JSONDecodeError as e:
        return {
            "status": "error",
            "error": f"Invalid JSON format: {str(e)}"
        }
    except Exception as e:
        return {
            "status": "error",
            "error": f"Error reading file: {str(e)}"
        }

    if not places_data:
        return {
            "status": "error",
            "error": "No data found in JSONL file"
        }

    # 날짜별로 장소 그룹화
    places_by_date = defaultdict(list)
    for place in places_data:
        # 필수 필드 검증
        required_fields = ['latitude', 'longitude', 'place_name', 'visit_date', 'visit_time', 'duration_minutes', 'activity']
        missing_fields = [field for field in required_fields if field not in place]
        if missing_fields:
            return {
                "status": "error",
                "error": f"Missing required fields: {', '.join(missing_fields)} in place: {place.get('place_name', 'Unknown')}"
            }

        visit_date = place['visit_date']
        places_by_date[visit_date].append(place)

    # 각 날짜의 장소들을 시간순으로 정렬
    for date in places_by_date:
        places_by_date[date].sort(key=lambda x: x['visit_time'])

    # 일정 생성
    days_itinerary = []

    for date in sorted(places_by_date.keys()):
        day_places = places_by_date[date]
        places_info = []
        routes_info = []
        total_distance = 0
        total_duration = 0

        # 각 장소 정보 추가
        for i, place in enumerate(day_places):
            place_info = {
                "order": i + 1,
                "place_name": place['place_name'],
                "location": {
                    "lat": place['latitude'],
                    "lng": place['longitude']
                },
                "visit_time": place['visit_time'],
                "duration_minutes": place['duration_minutes'],
                "activity": place['activity'],
                "marker_label": str(i + 1)
            }
            places_info.append(place_info)

            # 다음 장소로의 경로 계산
            if i < len(day_places) - 1:
                next_place = day_places[i + 1]

                # Routes API 호출
                route_result = _calculate_route(
                    origin_lat=place['latitude'],
                    origin_lng=place['longitude'],
                    destination_lat=next_place['latitude'],
                    destination_lng=next_place['longitude'],
                    travel_mode=travel_mode,
                    api_key=api_key
                )

                if route_result['status'] == 'success':
                    route = route_result['route']
                    route_info = {
                        "from_place": place['place_name'],
                        "to_place": next_place['place_name'],
                        "encoded_polyline": route['encoded_polyline'],
                        "distance_meters": route['distance_meters'],
                        "duration_seconds": route['duration_seconds'],
                        "start_location": route['start_location'],
                        "end_location": route['end_location']
                    }
                    routes_info.append(route_info)
                    total_distance += route['distance_meters']
                    total_duration += route['duration_seconds']

            # 장소에서 머무는 시간도 총 시간에 추가
            total_duration += place['duration_minutes'] * 60

        day_info = {
            "date": date,
            "day_of_week": datetime.strptime(date, "%Y-%m-%d").strftime("%A"),
            "places": places_info,
            "routes": routes_info,
            "total_distance_km": round(total_distance / 1000, 2),
            "total_duration_minutes": round(total_duration / 60),
            "total_travel_time_minutes": round((total_duration - sum(p['duration_minutes'] * 60 for p in day_places)) / 60),
            "total_activity_time_minutes": sum(p['duration_minutes'] for p in day_places)
        }
        days_itinerary.append(day_info)

    # 최종 일정 생성
    itinerary = {
        "travel_mode": travel_mode,
        "days": days_itinerary,
        "total_places": sum(len(day['places']) for day in days_itinerary),
        "total_days": len(days_itinerary),
        "total_distance_km": sum(day['total_distance_km'] for day in days_itinerary),
        "total_duration_minutes": sum(day['total_duration_minutes'] for day in days_itinerary)
    }

    return {
        "status": "success",
        "itinerary": itinerary
    }


def _calculate_route(
    origin_lat: float,
    origin_lng: float,
    destination_lat: float,
    destination_lng: float,
    travel_mode: str,
    api_key: str
) -> Dict[str, Any]:
    """
    내부 함수: 두 지점 간의 경로를 계산합니다.
    """
    url = "https://routes.googleapis.com/directions/v2:computeRoutes"

    headers = {
        "Content-Type": "application/json",
        "X-Goog-Api-Key": api_key,
        "X-Goog-FieldMask": "routes.duration,routes.distanceMeters,routes.polyline.encodedPolyline"
    }

    payload = {
        "origin": {
            "location": {
                "latLng": {
                    "latitude": origin_lat,
                    "longitude": origin_lng
                }
            }
        },
        "destination": {
            "location": {
                "latLng": {
                    "latitude": destination_lat,
                    "longitude": destination_lng
                }
            }
        },
        "travelMode": travel_mode,
        "routingPreference": "TRAFFIC_AWARE" if travel_mode == "DRIVE" else "TRAFFIC_UNAWARE",
        "computeAlternativeRoutes": False
    }

    try:
        response = requests.post(url, json=payload, headers=headers)
        response.raise_for_status()

        data = response.json()
        routes = data.get("routes", [])

        if not routes:
            return {"status": "error", "error": "No route found"}

        route = routes[0]
        duration_str = route.get("duration", "0s")
        duration_seconds = int(duration_str.rstrip("s"))

        return {
            "status": "success",
            "route": {
                "encoded_polyline": route.get("polyline", {}).get("encodedPolyline", ""),
                "distance_meters": route.get("distanceMeters", 0),
                "duration_seconds": duration_seconds,
                "start_location": {"lat": origin_lat, "lng": origin_lng},
                "end_location": {"lat": destination_lat, "lng": destination_lng}
            }
        }

    except Exception as e:
        return {
            "status": "error",
            "error": str(e)
        }


# Gemini Function Calling Schema
GEMINI_FUNCTION_DECLARATION = {
    "name": "create_itinerary_from_jsonl",
    "description": "JSONL 파일에서 여행 일정을 생성합니다. 각 장소의 GPS 좌표, 이름, 방문 시간, 활동 정보를 읽어서 날짜별로 그룹화하고, 장소 간 이동 경로를 자동으로 계산합니다. 결과는 지도에 마커와 경로를 표시할 수 있는 JSON 형식으로 반환됩니다. JSONL 파일의 각 줄에는 latitude, longitude, place_name, visit_date(YYYY-MM-DD), visit_time(HH:MM), duration_minutes, activity 필드가 필요합니다.",
    "parameters": {
        "type": "object",
        "properties": {
            "jsonl_file_path": {
                "type": "string",
                "description": "여행 장소 정보가 담긴 JSONL 파일의 경로"
            },
            "travel_mode": {
                "type": "string",
                "description": "장소 간 이동 방식. 'DRIVE'(자동차), 'WALK'(도보), 'BICYCLE'(자전거), 'TRANSIT'(대중교통) 중 하나. 기본값은 'DRIVE'",
                "enum": ["DRIVE", "WALK", "BICYCLE", "TRANSIT"],
                "default": "DRIVE"
            }
        },
        "required": ["jsonl_file_path"]
    }
}


if __name__ == "__main__":
    # 테스트 예제 - 샘플 JSONL 파일 생성
    print("=== Create Itinerary Tool Test ===\n")

    # 샘플 데이터 생성
    sample_data = [
        {
            "latitude": 37.5665,
            "longitude": 126.9780,
            "place_name": "Seoul City Hall",
            "visit_date": "2025-01-15",
            "visit_time": "09:00",
            "duration_minutes": 30,
            "activity": "Visit and take photos"
        },
        {
            "latitude": 37.5511,
            "longitude": 126.9882,
            "place_name": "N Seoul Tower",
            "visit_date": "2025-01-15",
            "visit_time": "10:00",
            "duration_minutes": 120,
            "activity": "Sightseeing and lunch"
        },
        {
            "latitude": 37.5796,
            "longitude": 126.9770,
            "place_name": "Gyeongbokgung Palace",
            "visit_date": "2025-01-15",
            "visit_time": "14:00",
            "duration_minutes": 90,
            "activity": "Palace tour and cultural experience"
        }
    ]

    # 임시 JSONL 파일 생성
    test_file = "test_itinerary.jsonl"
    with open(test_file, 'w', encoding='utf-8') as f:
        for item in sample_data:
            f.write(json.dumps(item, ensure_ascii=False) + '\n')

    print(f"Created test file: {test_file}")
    print(f"Sample data contains {len(sample_data)} places\n")

    # 일정 생성
    result = create_itinerary_from_jsonl(
        jsonl_file_path=test_file,
        travel_mode="DRIVE"
    )

    print(f"Status: {result['status']}\n")

    if result['status'] == 'success':
        itinerary = result['itinerary']
        print(f"Total Days: {itinerary['total_days']}")
        print(f"Total Places: {itinerary['total_places']}")
        print(f"Travel Mode: {itinerary['travel_mode']}")
        print(f"Total Distance: {itinerary['total_distance_km']} km")
        print(f"Total Duration: {itinerary['total_duration_minutes']} minutes\n")

        for day in itinerary['days']:
            print(f"\n{'='*60}")
            print(f"Date: {day['date']} ({day['day_of_week']})")
            print(f"Places: {len(day['places'])}")
            print(f"Distance: {day['total_distance_km']} km")
            print(f"Total Time: {day['total_duration_minutes']} minutes")
            print(f"  - Travel: {day['total_travel_time_minutes']} min")
            print(f"  - Activities: {day['total_activity_time_minutes']} min")

            print(f"\n{' '*4}Schedule:")
            for place in day['places']:
                print(f"\n{' '*4}{place['order']}. {place['place_name']}")
                print(f"{' '*7}Time: {place['visit_time']} ({place['duration_minutes']} min)")
                print(f"{' '*7}Activity: {place['activity']}")
                print(f"{' '*7}Location: {place['location']}")

            print(f"\n{' '*4}Routes:")
            for i, route in enumerate(day['routes'], 1):
                print(f"\n{' '*4}Route {i}: {route['from_place']} → {route['to_place']}")
                print(f"{' '*7}Distance: {route['distance_meters']}m ({route['distance_meters']/1000:.2f}km)")
                print(f"{' '*7}Duration: {route['duration_seconds']}s ({route['duration_seconds']/60:.1f}min)")
                print(f"{' '*7}Polyline: {route['encoded_polyline'][:50]}...")

        print(f"\n{'='*60}\n")
        print("Complete itinerary JSON has been generated!")
        print("This JSON can be used to display markers and routes on a map.")

    else:
        print(f"Error: {result.get('error')}")

    # 테스트 파일 정리
    import os
    if os.path.exists(test_file):
        os.remove(test_file)
        print(f"\nCleaned up test file: {test_file}")
