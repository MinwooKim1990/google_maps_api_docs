"""
Gemini Tool: Nearby Places Search

This tool searches for places near a given GPS location based on place type.
It uses Google Places API (New) to find nearby places within a specified radius.
"""

import os
import requests
from typing import List, Dict, Any, Optional


def search_nearby_places(
    latitude: float,
    longitude: float,
    place_type: str,
    max_results: int = 5,
    radius: float = 5000.0,
    api_key: Optional[str] = None
) -> Dict[str, Any]:
    """
    현재 위치 근처의 특정 종류의 장소들을 검색합니다.

    GPS 좌표와 장소 종류를 입력받아 해당 위치 근처의 장소들을 찾습니다.
    예: 카페, 레스토랑, 박물관 등

    Args:
        latitude (float): 검색 중심 위치의 위도 (-90 ~ 90)
        longitude (float): 검색 중심 위치의 경도 (-180 ~ 180)
        place_type (str): 검색할 장소 종류 (예: 'restaurant', 'cafe', 'museum', 'park', 'hotel')
        max_results (int): 반환할 최대 결과 개수 (기본값: 5, 최대: 20)
        radius (float): 검색 반경 (미터 단위, 기본값: 5000, 최대: 50000)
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
                        "user_ratings_total": Optional[int]
                    },
                    ...
                ],
                "search_location": {"lat": float, "lng": float},
                "search_radius": float,
                "place_type": str,
                "total_results": int,
                "error": Optional[str]
            }

    Example:
        >>> result = search_nearby_places(
        ...     latitude=37.5665,
        ...     longitude=126.9780,
        ...     place_type="restaurant",
        ...     max_results=10,
        ...     radius=1000
        ... )
        >>> print(f"Found {result['total_results']} restaurants")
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
    if not (-90 <= latitude <= 90):
        return {
            "status": "error",
            "error": f"Invalid latitude: {latitude}. Must be between -90 and 90.",
            "places": [],
            "total_results": 0
        }

    if not (-180 <= longitude <= 180):
        return {
            "status": "error",
            "error": f"Invalid longitude: {longitude}. Must be between -180 and 180.",
            "places": [],
            "total_results": 0
        }

    if radius > 50000:
        radius = 50000

    if max_results > 20:
        max_results = 20

    # Places API (New) - Nearby Search 엔드포인트
    url = "https://places.googleapis.com/v1/places:searchNearby"

    # 요청 헤더
    headers = {
        "Content-Type": "application/json",
        "X-Goog-Api-Key": api_key,
        "X-Goog-FieldMask": "places.id,places.displayName,places.formattedAddress,places.location,places.types,places.rating,places.userRatingCount,places.priceLevel,places.businessStatus"
    }

    # 요청 바디
    payload = {
        "includedTypes": [place_type],
        "maxResultCount": max_results,
        "locationRestriction": {
            "circle": {
                "center": {
                    "latitude": latitude,
                    "longitude": longitude
                },
                "radius": radius
            }
        },
        "rankPreference": "POPULARITY"
    }

    try:
        response = requests.post(url, json=payload, headers=headers)
        response.raise_for_status()

        data = response.json()
        places = data.get("places", [])

        # 결과 정리
        formatted_places = []
        for place in places:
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
                "business_status": place.get("businessStatus")
            }
            formatted_places.append(formatted_place)

        return {
            "status": "success",
            "places": formatted_places,
            "search_location": {
                "lat": latitude,
                "lng": longitude
            },
            "search_radius": radius,
            "place_type": place_type,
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
    "name": "search_nearby_places",
    "description": "현재 위치(GPS 좌표) 근처에서 특정 종류의 장소들을 검색합니다. 카페, 레스토랑, 박물관, 공원 등 다양한 장소를 찾을 수 있습니다.",
    "parameters": {
        "type": "object",
        "properties": {
            "latitude": {
                "type": "number",
                "description": "검색 중심 위치의 위도 (예: 37.5665). -90에서 90 사이의 값"
            },
            "longitude": {
                "type": "number",
                "description": "검색 중심 위치의 경도 (예: 126.9780). -180에서 180 사이의 값"
            },
            "place_type": {
                "type": "string",
                "description": "검색할 장소의 종류. 예: 'restaurant'(레스토랑), 'cafe'(카페), 'museum'(박물관), 'park'(공원), 'hotel'(호텔), 'shopping_mall'(쇼핑몰), 'tourist_attraction'(관광명소), 'hospital'(병원), 'pharmacy'(약국), 'gas_station'(주유소) 등"
            },
            "max_results": {
                "type": "integer",
                "description": "반환할 최대 결과 개수. 기본값은 5이고, 최대 20까지 가능합니다.",
                "default": 5
            },
            "radius": {
                "type": "number",
                "description": "검색 반경 (미터 단위). 기본값은 5000m(5km)이고, 최대 50000m(50km)까지 가능합니다.",
                "default": 5000.0
            }
        },
        "required": ["latitude", "longitude", "place_type"]
    }
}


if __name__ == "__main__":
    # 테스트 예제
    print("=== Nearby Places Search Tool Test ===\n")

    # 서울 시청 근처 카페 검색
    result = search_nearby_places(
        latitude=37.5665,
        longitude=126.9780,
        place_type="cafe",
        max_results=5,
        radius=1000
    )

    print(f"Status: {result['status']}")
    if result['status'] == 'success':
        print(f"Found {result['total_results']} places")
        for i, place in enumerate(result['places'], 1):
            print(f"\n{i}. {place['name']}")
            print(f"   Address: {place['address']}")
            print(f"   Location: {place['location']}")
            if place.get('rating'):
                print(f"   Rating: {place['rating']} ({place.get('user_ratings_total', 0)} reviews)")
    else:
        print(f"Error: {result.get('error')}")
