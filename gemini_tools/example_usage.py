"""
Gemini Google Maps Tools - Usage Example

This example demonstrates how to use all four tools with Gemini model.
"""

import os
import json
import google.generativeai as genai

# Import tools and their Gemini function declarations
from nearby_places_search import search_nearby_places, GEMINI_FUNCTION_DECLARATION as nearby_search_declaration
from place_text_search import search_place_by_text, GEMINI_FUNCTION_DECLARATION as text_search_declaration
from get_route_directions import get_route_directions, GEMINI_FUNCTION_DECLARATION as route_declaration
from create_itinerary import create_itinerary_from_jsonl, GEMINI_FUNCTION_DECLARATION as itinerary_declaration


def setup_gemini_model(gemini_api_key: str):
    """
    Gemini 모델을 설정하고 Google Maps 도구들을 등록합니다.

    Args:
        gemini_api_key: Gemini API 키

    Returns:
        설정된 GenerativeModel 인스턴스
    """
    genai.configure(api_key=gemini_api_key)

    # 모든 도구를 포함한 모델 생성
    model = genai.GenerativeModel(
        model_name='gemini-2.0-flash-exp',
        tools=[
            nearby_search_declaration,
            text_search_declaration,
            route_declaration,
            itinerary_declaration
        ]
    )

    return model


def handle_function_calls(chat, response, tools_map):
    """
    Gemini의 함수 호출을 처리하고 결과를 반환합니다.

    Args:
        chat: ChatSession 인스턴스
        response: Gemini의 응답
        tools_map: 함수 이름과 실제 함수의 매핑

    Returns:
        최종 텍스트 응답
    """
    # 함수 호출이 있는지 확인
    if not response.candidates[0].content.parts:
        return response.text

    part = response.candidates[0].content.parts[0]

    # 함수 호출 처리
    if hasattr(part, 'function_call') and part.function_call:
        function_call = part.function_call
        function_name = function_call.name
        function_args = dict(function_call.args)

        print(f"\n🔧 Calling function: {function_name}")
        print(f"📝 Arguments: {json.dumps(function_args, indent=2, ensure_ascii=False)}")

        # 함수 실행
        if function_name in tools_map:
            result = tools_map[function_name](**function_args)
            print(f"✅ Function result received")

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

            return response.text
        else:
            return f"Error: Unknown function {function_name}"

    return response.text


def main():
    """
    메인 실행 함수
    """
    print("=" * 70)
    print("Gemini Google Maps Tools - Interactive Demo")
    print("=" * 70)

    # API 키 확인
    gemini_api_key = os.getenv("GEMINI_API_KEY")
    google_maps_api_key = os.getenv("GOOGLE_MAPS_API_KEY")

    if not gemini_api_key:
        print("\n❌ Error: GEMINI_API_KEY environment variable not set")
        print("Please set it with: export GEMINI_API_KEY='your-key-here'")
        return

    if not google_maps_api_key:
        print("\n❌ Error: GOOGLE_MAPS_API_KEY environment variable not set")
        print("Please set it with: export GOOGLE_MAPS_API_KEY='your-key-here'")
        return

    print("\n✅ API keys loaded")

    # 도구 매핑
    tools_map = {
        "search_nearby_places": search_nearby_places,
        "search_place_by_text": search_place_by_text,
        "get_route_directions": get_route_directions,
        "create_itinerary_from_jsonl": create_itinerary_from_jsonl
    }

    # Gemini 모델 설정
    model = setup_gemini_model(gemini_api_key)
    print("✅ Gemini model configured with Google Maps tools")

    # 채팅 시작
    chat = model.start_chat()

    # 예제 시나리오들
    scenarios = [
        {
            "name": "주변 장소 검색",
            "prompt": "서울 시청(위도 37.5665, 경도 126.9780) 근처 반경 1km 이내의 카페 5곳을 찾아서 이름과 평점을 알려줘."
        },
        {
            "name": "특정 장소 검색",
            "prompt": "도쿄타워의 정보를 알려줘. 주소, 위치, 평점, 영업시간 등을 포함해서."
        },
        {
            "name": "경로 찾기",
            "prompt": "서울 시청(위도 37.5665, 경도 126.9780)에서 남산타워(위도 37.5511, 경도 126.9882)까지 걸어가는 경로를 알려줘. 거리와 소요시간을 포함해서."
        }
    ]

    print("\n" + "=" * 70)
    print("Starting Interactive Demo")
    print("=" * 70)

    # 각 시나리오 실행
    for i, scenario in enumerate(scenarios, 1):
        print(f"\n\n{'='*70}")
        print(f"시나리오 {i}: {scenario['name']}")
        print(f"{'='*70}")
        print(f"\n💬 User: {scenario['prompt']}")

        # 메시지 전송
        response = chat.send_message(scenario['prompt'])

        # 함수 호출 처리
        final_response = handle_function_calls(chat, response, tools_map)

        print(f"\n🤖 Gemini: {final_response}")

    # 대화형 모드
    print("\n\n" + "=" * 70)
    print("Interactive Mode (Type 'quit' to exit)")
    print("=" * 70)
    print("\n사용 가능한 기능:")
    print("  1. 주변 장소 검색: '서울역 근처 레스토랑 찾아줘'")
    print("  2. 특정 장소 검색: '에펠탑 정보 알려줘'")
    print("  3. 경로 찾기: '강남역에서 신촌까지 가는 방법 알려줘'")
    print("  4. 일정 만들기: 'trip.jsonl 파일로 여행 계획 만들어줘'\n")

    while True:
        try:
            user_input = input("\n💬 You: ").strip()

            if user_input.lower() in ['quit', 'exit', '종료']:
                print("\n👋 Goodbye!")
                break

            if not user_input:
                continue

            # 메시지 전송
            response = chat.send_message(user_input)

            # 함수 호출 처리
            final_response = handle_function_calls(chat, response, tools_map)

            print(f"\n🤖 Gemini: {final_response}")

        except KeyboardInterrupt:
            print("\n\n👋 Goodbye!")
            break
        except Exception as e:
            print(f"\n❌ Error: {str(e)}")


if __name__ == "__main__":
    main()
