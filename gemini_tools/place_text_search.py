"""
Gemini Tool: Place Text Search

This tool searches for specific places using text queries.
It uses Google Places API (New) to find places by name or description.
"""

import os
import requests
from typing import List, Dict, Any, Optional


def search_place_by_text(
    query: str,
    max_results: int = 5,
    location_bias_lat: Optional[float] = None,
    location_bias_lng: Optional[float] = None,
    api_key: Optional[str] = None
) -> Dict[str, Any]:
    """
    텍스트 쿼리를 사용하여 특정 장소를 검색합니다.

    장소 이름이나 설명을 입력받아 해당하는 장소들을 찾습니다.
    예: "도쿄타워", "에펠탑", "서울 남산타워" 등

    Args:
        query (str): 검색할 장소 이름 또는 설명 (예: "Tokyo Tower", "Eiffel Tower", "Starbucks Seoul Station")
        max_results (int): 반환할 최대 결과 개수 (기본값: 5, 최대: 20)
        location_bias_lat (Optional[float]): 검색 결과를 편향시킬 위도 (선택사항)
        location_bias_lng (Optional[float]): 검색 결과를 편향시킬 경도 (선택사항)
        api_key (Optional[str]): Google Places API 키 (없으면 환경변수 GOOGLE_MAPS_API_KEY 사용)

    Returns:
        Dict[str, Any]: 검색 결과를 포함하는 딕셔너리
            {
                "status": "success" or "error",
                "places": [
                    {
                        "place_id": str,
                        "name": str,
                        "address": str,
                        "location": {"lat": float, "lng": float},
                        "types": List[str],
                        "rating": Optional[float],
                        "user_ratings_total": Optional[int],
                        "opening_hours": Optional[Dict],
                        "phone_number": Optional[str],
                        "website": Optional[str],
                        "google_maps_uri": Optional[str]
                    },
                    ...
                ],
                "query": str,
                "total_results": int,
                "error": Optional[str]
            }

    Example:
        >>> result = search_place_by_text(
        ...     query="Tokyo Tower",
        ...     max_results=3
        ... )
        >>> if result['status'] == 'success' and result['total_results'] > 0:
        ...     place = result['places'][0]
        ...     print(f"{place['name']}: {place['location']}")
    """
    # API 키 가져오기
    if api_key is None:
        api_key = os.getenv("GOOGLE_MAPS_API_KEY")

    if not api_key:
        return {
            "status": "error",
            "error": "API key is required. Set GOOGLE_MAPS_API_KEY environment variable or pass api_key parameter.",
            "places": [],
            "total_results": 0
        }

    # 입력 검증
    if not query or not query.strip():
        return {
            "status": "error",
            "error": "Query cannot be empty.",
            "places": [],
            "total_results": 0
        }

    if max_results > 20:
        max_results = 20

    # Places API (New) - Text Search 엔드포인트
    url = "https://places.googleapis.com/v1/places:searchText"

    # 요청 헤더
    headers = {
        "Content-Type": "application/json",
        "X-Goog-Api-Key": api_key,
        "X-Goog-FieldMask": "places.id,places.displayName,places.formattedAddress,places.location,places.types,places.rating,places.userRatingCount,places.priceLevel,places.businessStatus,places.currentOpeningHours,places.internationalPhoneNumber,places.websiteUri,places.googleMapsUri"
    }

    # 요청 바디
    payload = {
        "textQuery": query,
        "maxResultCount": max_results
    }

    # 위치 바이어스 추가 (선택사항)
    if location_bias_lat is not None and location_bias_lng is not None:
        if -90 <= location_bias_lat <= 90 and -180 <= location_bias_lng <= 180:
            payload["locationBias"] = {
                "circle": {
                    "center": {
                        "latitude": location_bias_lat,
                        "longitude": location_bias_lng
                    },
                    "radius": 50000.0  # 50km 반경
                }
            }

    try:
        response = requests.post(url, json=payload, headers=headers)
        response.raise_for_status()

        data = response.json()
        places = data.get("places", [])

        # 결과 정리
        formatted_places = []
        for place in places:
            # Opening hours 정보 처리
            opening_hours = None
            if "currentOpeningHours" in place:
                opening_hours_data = place["currentOpeningHours"]
                opening_hours = {
                    "open_now": opening_hours_data.get("openNow"),
                    "weekday_text": opening_hours_data.get("weekdayDescriptions", [])
                }

            formatted_place = {
                "place_id": place.get("id", ""),
                "name": place.get("displayName", {}).get("text", "Unknown"),
                "address": place.get("formattedAddress", ""),
                "location": {
                    "lat": place.get("location", {}).get("latitude", 0),
                    "lng": place.get("location", {}).get("longitude", 0)
                },
                "types": place.get("types", []),
                "rating": place.get("rating"),
                "user_ratings_total": place.get("userRatingCount"),
                "price_level": place.get("priceLevel"),
                "business_status": place.get("businessStatus"),
                "opening_hours": opening_hours,
                "phone_number": place.get("internationalPhoneNumber"),
                "website": place.get("websiteUri"),
                "google_maps_uri": place.get("googleMapsUri")
            }
            formatted_places.append(formatted_place)

        return {
            "status": "success",
            "places": formatted_places,
            "query": query,
            "total_results": len(formatted_places)
        }

    except requests.exceptions.RequestException as e:
        return {
            "status": "error",
            "error": f"API request failed: {str(e)}",
            "places": [],
            "total_results": 0
        }


# Gemini Function Calling Schema
GEMINI_FUNCTION_DECLARATION = {
    "name": "search_place_by_text",
    "description": "텍스트 쿼리를 사용하여 특정 장소를 검색합니다. 장소 이름(예: '도쿄타워', '에펠탑')이나 설명을 입력하면 해당하는 장소의 정보를 찾아줍니다. Places API를 사용하여 장소의 상세 정보(주소, 위치, 평점, 영업시간, 연락처 등)를 제공합니다.",
    "parameters": {
        "type": "object",
        "properties": {
            "query": {
                "type": "string",
                "description": "검색할 장소의 이름이나 설명. 예: 'Tokyo Tower', 'Eiffel Tower Paris', 'Starbucks Seoul Station', '서울 남산타워'"
            },
            "max_results": {
                "type": "integer",
                "description": "반환할 최대 결과 개수. 기본값은 5이고, 최대 20까지 가능합니다.",
                "default": 5
            },
            "location_bias_lat": {
                "type": "number",
                "description": "검색 결과를 특정 위치 근처로 편향시키고 싶을 때 사용하는 위도 (선택사항). -90에서 90 사이의 값"
            },
            "location_bias_lng": {
                "type": "number",
                "description": "검색 결과를 특정 위치 근처로 편향시키고 싶을 때 사용하는 경도 (선택사항). -180에서 180 사이의 값"
            }
        },
        "required": ["query"]
    }
}


if __name__ == "__main__":
    # 테스트 예제
    print("=== Place Text Search Tool Test ===\n")

    # 도쿄타워 검색
    result = search_place_by_text(
        query="Tokyo Tower",
        max_results=3
    )

    print(f"Query: {result.get('query')}")
    print(f"Status: {result['status']}")

    if result['status'] == 'success':
        print(f"Found {result['total_results']} places\n")
        for i, place in enumerate(result['places'], 1):
            print(f"{i}. {place['name']}")
            print(f"   Place ID: {place['place_id']}")
            print(f"   Address: {place['address']}")
            print(f"   Location: {place['location']}")
            if place.get('rating'):
                print(f"   Rating: {place['rating']} ({place.get('user_ratings_total', 0)} reviews)")
            if place.get('phone_number'):
                print(f"   Phone: {place['phone_number']}")
            if place.get('website'):
                print(f"   Website: {place['website']}")
            if place.get('google_maps_uri'):
                print(f"   Google Maps: {place['google_maps_uri']}")
            if place.get('opening_hours'):
                print(f"   Open Now: {place['opening_hours'].get('open_now')}")
            print()
    else:
        print(f"Error: {result.get('error')}")
