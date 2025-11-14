# Gemini Google Maps Tools

Google Maps API(Places API, Routes API)를 사용하는 Gemini 모델용 도구 모음입니다.

## 도구 목록

### 1. Nearby Places Search (`nearby_places_search.py`)
현재 위치(GPS 좌표) 근처에서 특정 종류의 장소들을 검색합니다.

**주요 기능:**
- GPS 좌표 기반 주변 장소 검색
- 장소 종류별 필터링 (카페, 레스토랑, 박물관 등)
- 검색 반경 및 결과 개수 설정
- 장소의 평점, 리뷰 수, 주소 등 상세 정보 제공

**사용 예시:**
```python
from nearby_places_search import search_nearby_places

result = search_nearby_places(
    latitude=37.5665,      # 서울 시청
    longitude=126.9780,
    place_type="cafe",     # 카페 검색
    max_results=10,
    radius=1000           # 1km 반경
)
```

### 2. Place Text Search (`place_text_search.py`)
텍스트 쿼리를 사용하여 특정 장소를 검색합니다.

**주요 기능:**
- 장소 이름으로 검색
- 상세한 장소 정보 제공 (주소, 위치, 평점, 영업시간, 연락처 등)
- 위치 기반 검색 결과 편향 가능
- Google Maps URI 제공

**사용 예시:**
```python
from place_text_search import search_place_by_text

result = search_place_by_text(
    query="Tokyo Tower",
    max_results=5,
    location_bias_lat=35.6586,  # 도쿄 근처로 편향
    location_bias_lng=139.7454
)
```

### 3. Get Route Directions (`get_route_directions.py`)
두 지점 간의 경로를 계산하고 encoded polyline을 반환합니다.

**주요 기능:**
- 다양한 이동 방식 지원 (자동차, 도보, 자전거, 대중교통)
- Encoded polyline 제공 (지도에 경로 그리기 용)
- 거리 및 소요 시간 계산
- 단계별 경로 안내

**사용 예시:**
```python
from get_route_directions import get_route_directions

result = get_route_directions(
    origin_lat=37.5665,       # 서울 시청
    origin_lng=126.9780,
    destination_lat=37.5511,  # 남산타워
    destination_lng=126.9882,
    travel_mode="WALK"        # 도보
)
```

### 4. Create Itinerary (`create_itinerary.py`)
JSONL 파일에서 여행 일정을 생성하고 경로를 자동으로 계산합니다.

**주요 기능:**
- JSONL 파일에서 여행 장소 정보 읽기
- 날짜별 일정 자동 그룹화
- 장소 간 이동 경로 자동 계산
- 지도 표시용 JSON 출력 (마커 + 경로)

**JSONL 파일 형식:**
```json
{"latitude": 37.5665, "longitude": 126.9780, "place_name": "Seoul City Hall", "visit_date": "2025-01-15", "visit_time": "09:00", "duration_minutes": 30, "activity": "Visit and take photos"}
{"latitude": 37.5511, "longitude": 126.9882, "place_name": "N Seoul Tower", "visit_date": "2025-01-15", "visit_time": "10:00", "duration_minutes": 120, "activity": "Sightseeing and lunch"}
```

**사용 예시:**
```python
from create_itinerary import create_itinerary_from_jsonl

result = create_itinerary_from_jsonl(
    jsonl_file_path="my_trip.jsonl",
    travel_mode="DRIVE"
)
```

## 설치

### 필수 패키지
```bash
pip install requests
```

### API 키 설정
Google Maps API 키가 필요합니다:

1. [Google Cloud Console](https://console.cloud.google.com/)에서 프로젝트 생성
2. Places API (New) 및 Routes API 활성화
3. API 키 생성
4. 환경변수로 설정:

```bash
export GOOGLE_MAPS_API_KEY="your-api-key-here"
```

또는 함수 호출 시 `api_key` 파라미터로 직접 전달할 수 있습니다.

## Gemini 모델과 함께 사용하기

### 1. 함수 선언 등록

```python
import google.generativeai as genai
from nearby_places_search import search_nearby_places, GEMINI_FUNCTION_DECLARATION as nearby_search_declaration
from place_text_search import search_place_by_text, GEMINI_FUNCTION_DECLARATION as text_search_declaration
from get_route_directions import get_route_directions, GEMINI_FUNCTION_DECLARATION as route_declaration
from create_itinerary import create_itinerary_from_jsonl, GEMINI_FUNCTION_DECLARATION as itinerary_declaration

# Gemini API 설정
genai.configure(api_key="YOUR_GEMINI_API_KEY")

# 도구 매핑
tools_map = {
    "search_nearby_places": search_nearby_places,
    "search_place_by_text": search_place_by_text,
    "get_route_directions": get_route_directions,
    "create_itinerary_from_jsonl": create_itinerary_from_jsonl
}

# 모델 생성 (도구 포함)
model = genai.GenerativeModel(
    model_name='gemini-2.0-flash-exp',
    tools=[
        nearby_search_declaration,
        text_search_declaration,
        route_declaration,
        itinerary_declaration
    ]
)
```

### 2. 대화형 사용

```python
chat = model.start_chat()

# 사용자 요청
response = chat.send_message("서울 시청 근처 카페 5곳 찾아줘")

# 함수 호출 처리
if response.candidates[0].content.parts[0].function_call:
    function_call = response.candidates[0].content.parts[0].function_call
    function_name = function_call.name
    function_args = dict(function_call.args)

    # 함수 실행
    result = tools_map[function_name](**function_args)

    # 결과를 Gemini에 전달
    response = chat.send_message(
        genai.protos.Content(
            parts=[genai.protos.Part(
                function_response=genai.protos.FunctionResponse(
                    name=function_name,
                    response={"result": result}
                )
            )]
        )
    )

    print(response.text)
```

## 사용 예시

### 예시 1: 주변 레스토랑 검색
```python
user: "도쿄타워 근처 레스토랑 10곳 추천해줘"
↓
Gemini가 search_nearby_places 함수 호출
→ 도쿄타워의 좌표 사용 (35.6586, 139.7454)
→ place_type="restaurant", max_results=10
↓
결과를 바탕으로 레스토랑 목록과 정보 제공
```

### 예시 2: 특정 장소 찾기
```python
user: "에펠탑 정보 알려줘"
↓
Gemini가 search_place_by_text 함수 호출
→ query="Eiffel Tower"
↓
에펠탑의 주소, 위치, 평점, 영업시간 등 제공
```

### 예시 3: 경로 찾기
```python
user: "서울역에서 남산타워까지 걸어가는 경로 알려줘"
↓
Gemini가 get_route_directions 함수 호출
→ origin: 서울역 좌표, destination: 남산타워 좌표
→ travel_mode="WALK"
↓
거리, 소요시간, 경로 정보 제공
```

### 예시 4: 여행 일정 생성
```python
user: "이 JSONL 파일로 여행 계획 만들어줘"
↓
Gemini가 create_itinerary_from_jsonl 함수 호출
→ jsonl_file_path="my_trip.jsonl"
→ travel_mode="DRIVE"
↓
날짜별 일정, 장소 정보, 이동 경로, 총 거리/시간 제공
```

## 지원하는 장소 종류 (place_type)

- `restaurant` - 레스토랑
- `cafe` - 카페
- `museum` - 박물관
- `park` - 공원
- `hotel` - 호텔
- `shopping_mall` - 쇼핑몰
- `tourist_attraction` - 관광명소
- `hospital` - 병원
- `pharmacy` - 약국
- `gas_station` - 주유소
- `atm` - ATM
- `bank` - 은행
- `bar` - 바
- `gym` - 체육관
- `library` - 도서관
- 그 외 다수... ([전체 목록 참조](https://developers.google.com/maps/documentation/places/web-service/place-types))

## 이동 방식 (travel_mode)

- `DRIVE` - 자동차
- `WALK` - 도보
- `BICYCLE` - 자전거
- `TRANSIT` - 대중교통

## 주의사항

1. **API 사용량**: Google Maps API는 사용량에 따라 과금됩니다. [요금 정보](https://developers.google.com/maps/billing-and-pricing/pricing)를 확인하세요.

2. **API 키 보안**: API 키는 절대 공개 저장소에 커밋하지 마세요. 환경변수나 비밀 관리 시스템을 사용하세요.

3. **요청 제한**:
   - Nearby Search: 반경 최대 50,000m, 결과 최대 20개
   - Text Search: 결과 최대 20개
   - Routes: 무제한이지만 요청당 과금

4. **좌표 범위**:
   - 위도(latitude): -90 ~ 90
   - 경도(longitude): -180 ~ 180

## 라이선스

이 도구들은 Google Maps Platform의 서비스를 사용합니다.
[Google Maps Platform 서비스 약관](https://cloud.google.com/maps-platform/terms)을 준수해야 합니다.

## 문제 해결

### API 키 오류
```
Error: API key is required
```
→ 환경변수 `GOOGLE_MAPS_API_KEY`를 설정하거나 함수 호출 시 `api_key` 파라미터를 전달하세요.

### 검색 결과 없음
```
No results found
```
→ 검색 조건(위치, 반경, 쿼리)을 조정해보세요.

### 경로 없음
```
No routes found
```
→ 출발지와 목적지가 너무 멀거나, 이동 방식으로 갈 수 없는 경로일 수 있습니다.

## 참고 자료

- [Google Places API (New) 문서](https://developers.google.com/maps/documentation/places/web-service/overview)
- [Google Routes API 문서](https://developers.google.com/maps/documentation/routes)
- [Gemini Function Calling 가이드](https://ai.google.dev/gemini-api/docs/function-calling)
