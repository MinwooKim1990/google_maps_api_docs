"""
Gemini Tool: Get Route Directions

This tool calculates routes between two locations and returns encoded polylines.
It uses Google Routes API to find routes for different travel modes.
"""

import os
import requests
from typing import Dict, Any, Optional, Literal


def get_route_directions(
    origin_lat: float,
    origin_lng: float,
    destination_lat: float,
    destination_lng: float,
    travel_mode: Literal["DRIVE", "WALK", "BICYCLE", "TRANSIT"] = "DRIVE",
    api_key: Optional[str] = None
) -> Dict[str, Any]:
    """
    두 지점 간의 경로를 계산하고 encoded polyline을 반환합니다.

    출발지와 목적지의 GPS 좌표를 입력받아 지정된 이동 방식(자동차, 도보, 자전거, 대중교통)으로
    경로를 계산하고 encoded polyline 형식으로 반환합니다.

    Args:
        origin_lat (float): 출발지 위도 (-90 ~ 90)
        origin_lng (float): 출발지 경도 (-180 ~ 180)
        destination_lat (float): 목적지 위도 (-90 ~ 90)
        destination_lng (float): 목적지 경도 (-180 ~ 180)
        travel_mode (str): 이동 방식
            - "DRIVE": 자동차 (기본값)
            - "WALK": 도보
            - "BICYCLE": 자전거
            - "TRANSIT": 대중교통
        api_key (Optional[str]): Google Routes API 키 (없으면 환경변수 GOOGLE_MAPS_API_KEY 사용)

    Returns:
        Dict[str, Any]: 경로 정보를 포함하는 딕셔너리
            {
                "status": "success" or "error",
                "route": {
                    "encoded_polyline": str,  # 경로를 나타내는 인코딩된 폴리라인
                    "distance_meters": int,   # 거리 (미터)
                    "duration": str,          # 소요 시간 (예: "1234s")
                    "duration_seconds": int,  # 소요 시간 (초)
                    "start_location": {"lat": float, "lng": float},
                    "end_location": {"lat": float, "lng": float},
                    "travel_mode": str,
                    "steps": [                # 단계별 경로 안내
                        {
                            "distance_meters": int,
                            "duration": str,
                            "instruction": str,
                            "encoded_polyline": str
                        },
                        ...
                    ]
                },
                "error": Optional[str]
            }

    Example:
        >>> result = get_route_directions(
        ...     origin_lat=37.5665,
        ...     origin_lng=126.9780,
        ...     destination_lat=37.5511,
        ...     destination_lng=126.9882,
        ...     travel_mode="WALK"
        ... )
        >>> if result['status'] == 'success':
        ...     print(f"Distance: {result['route']['distance_meters']}m")
        ...     print(f"Polyline: {result['route']['encoded_polyline']}")
    """
    # API 키 가져오기
    if api_key is None:
        api_key = os.getenv("GOOGLE_MAPS_API_KEY")

    if not api_key:
        return {
            "status": "error",
            "error": "API key is required. Set GOOGLE_MAPS_API_KEY environment variable or pass api_key parameter."
        }

    # 입력 검증
    if not (-90 <= origin_lat <= 90) or not (-90 <= destination_lat <= 90):
        return {
            "status": "error",
            "error": "Invalid latitude. Must be between -90 and 90."
        }

    if not (-180 <= origin_lng <= 180) or not (-180 <= destination_lng <= 180):
        return {
            "status": "error",
            "error": "Invalid longitude. Must be between -180 and 180."
        }

    # Routes API v2 엔드포인트
    url = "https://routes.googleapis.com/directions/v2:computeRoutes"

    # 요청 헤더
    headers = {
        "Content-Type": "application/json",
        "X-Goog-Api-Key": api_key,
        "X-Goog-FieldMask": "routes.duration,routes.distanceMeters,routes.polyline.encodedPolyline,routes.legs.steps.distanceMeters,routes.legs.steps.staticDuration,routes.legs.steps.polyline.encodedPolyline,routes.legs.steps.navigationInstruction"
    }

    # 요청 바디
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
        "computeAlternativeRoutes": False,
        "routeModifiers": {
            "avoidTolls": False,
            "avoidHighways": False,
            "avoidFerries": False
        },
        "languageCode": "ko",
        "units": "METRIC"
    }

    try:
        response = requests.post(url, json=payload, headers=headers)
        response.raise_for_status()

        data = response.json()
        routes = data.get("routes", [])

        if not routes:
            return {
                "status": "error",
                "error": "No routes found between the specified locations."
            }

        # 첫 번째 경로 사용
        route = routes[0]

        # Duration 파싱 (예: "1234s" -> 1234)
        duration_str = route.get("duration", "0s")
        duration_seconds = int(duration_str.rstrip("s"))

        # Steps 정보 추출
        steps = []
        legs = route.get("legs", [])
        if legs:
            for step in legs[0].get("steps", []):
                step_info = {
                    "distance_meters": step.get("distanceMeters", 0),
                    "duration": step.get("staticDuration", "0s"),
                    "encoded_polyline": step.get("polyline", {}).get("encodedPolyline", "")
                }

                # Navigation instruction이 있으면 추가
                if "navigationInstruction" in step:
                    nav = step["navigationInstruction"]
                    step_info["instruction"] = nav.get("instructions", "")
                    step_info["maneuver"] = nav.get("maneuver", "")

                steps.append(step_info)

        route_info = {
            "encoded_polyline": route.get("polyline", {}).get("encodedPolyline", ""),
            "distance_meters": route.get("distanceMeters", 0),
            "duration": duration_str,
            "duration_seconds": duration_seconds,
            "start_location": {
                "lat": origin_lat,
                "lng": origin_lng
            },
            "end_location": {
                "lat": destination_lat,
                "lng": destination_lng
            },
            "travel_mode": travel_mode,
            "steps": steps
        }

        return {
            "status": "success",
            "route": route_info
        }

    except requests.exceptions.HTTPError as e:
        error_msg = f"API request failed: {str(e)}"
        try:
            error_data = e.response.json()
            if "error" in error_data:
                error_msg += f" - {error_data['error'].get('message', '')}"
        except:
            pass
        return {
            "status": "error",
            "error": error_msg
        }
    except requests.exceptions.RequestException as e:
        return {
            "status": "error",
            "error": f"Network error: {str(e)}"
        }
    except Exception as e:
        return {
            "status": "error",
            "error": f"Unexpected error: {str(e)}"
        }


# Gemini Function Calling Schema
GEMINI_FUNCTION_DECLARATION = {
    "name": "get_route_directions",
    "description": "두 지점(GPS 좌표) 간의 경로를 계산하고 encoded polyline을 반환합니다. 자동차, 도보, 자전거, 대중교통 등 다양한 이동 방식을 지원하며, 거리와 소요 시간 정보도 함께 제공합니다. 반환된 encoded polyline은 지도에 경로를 그리는 데 사용할 수 있습니다.",
    "parameters": {
        "type": "object",
        "properties": {
            "origin_lat": {
                "type": "number",
                "description": "출발지의 위도. -90에서 90 사이의 값 (예: 37.5665)"
            },
            "origin_lng": {
                "type": "number",
                "description": "출발지의 경도. -180에서 180 사이의 값 (예: 126.9780)"
            },
            "destination_lat": {
                "type": "number",
                "description": "목적지의 위도. -90에서 90 사이의 값 (예: 37.5511)"
            },
            "destination_lng": {
                "type": "number",
                "description": "목적지의 경도. -180에서 180 사이의 값 (예: 126.9882)"
            },
            "travel_mode": {
                "type": "string",
                "description": "이동 방식. 'DRIVE'(자동차), 'WALK'(도보), 'BICYCLE'(자전거), 'TRANSIT'(대중교통) 중 하나. 기본값은 'DRIVE'",
                "enum": ["DRIVE", "WALK", "BICYCLE", "TRANSIT"],
                "default": "DRIVE"
            }
        },
        "required": ["origin_lat", "origin_lng", "destination_lat", "destination_lng"]
    }
}


if __name__ == "__main__":
    # 테스트 예제
    print("=== Get Route Directions Tool Test ===\n")

    # 서울 시청에서 남산타워까지 도보 경로
    result = get_route_directions(
        origin_lat=37.5665,   # 서울 시청
        origin_lng=126.9780,
        destination_lat=37.5511,  # 남산타워
        destination_lng=126.9882,
        travel_mode="WALK"
    )

    print(f"Status: {result['status']}")

    if result['status'] == 'success':
        route = result['route']
        print(f"\nTravel Mode: {route['travel_mode']}")
        print(f"Distance: {route['distance_meters']}m ({route['distance_meters'] / 1000:.2f}km)")
        print(f"Duration: {route['duration_seconds']}s ({route['duration_seconds'] / 60:.1f} minutes)")
        print(f"\nEncoded Polyline: {route['encoded_polyline'][:100]}...")
        print(f"\nTotal Steps: {len(route['steps'])}")

        if route['steps']:
            print("\nFirst 3 steps:")
            for i, step in enumerate(route['steps'][:3], 1):
                print(f"\n  Step {i}:")
                print(f"    Distance: {step['distance_meters']}m")
                print(f"    Duration: {step['duration']}")
                if 'instruction' in step:
                    print(f"    Instruction: {step['instruction']}")
    else:
        print(f"Error: {result.get('error')}")
