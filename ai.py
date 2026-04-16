import json
import anthropic

client = anthropic.Anthropic()

SYSTEM_PROMPT = """당신은 문서를 PPT 슬라이드로 구조화하는 전문가입니다.

규칙:
- 문서의 핵심 내용을 슬라이드 단위로 논리적으로 분류하세요.
- 각 슬라이드는 하나의 주제만 다룹니다.
- bullets는 핵심 포인트만 간결하게 (슬라이드당 3~6개).
- 첫 슬라이드는 전체 제목과 문서의 핵심 요약으로 구성하세요.
- 슬라이드 수는 내용에 맞게 자동 결정 (최소 3개, 최대 15개).
- 반드시 JSON 형식으로만 응답하세요. 다른 텍스트는 포함하지 마세요."""


def structure_to_slides(text: str) -> list[dict]:
    message = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=4096,
        system=[
            {
                "type": "text",
                "text": SYSTEM_PROMPT,
                "cache_control": {"type": "ephemeral"},
            }
        ],
        messages=[
            {
                "role": "user",
                "content": f"""다음 문서를 PPT 슬라이드로 구조화해주세요.

응답 형식 (JSON만):
{{
  "slides": [
    {{
      "title": "슬라이드 제목",
      "bullets": ["포인트 1", "포인트 2", "포인트 3"]
    }}
  ]
}}

문서 내용:
{text}""",
            }
        ],
    )

    response_text = message.content[0].text.strip()

    # JSON 블록 추출
    if "```" in response_text:
        start = response_text.find("```")
        end = response_text.rfind("```")
        response_text = response_text[start + 3 : end].strip()
        if response_text.startswith("json"):
            response_text = response_text[4:].strip()

    data = json.loads(response_text)
    slides = data["slides"]

    if not slides:
        raise ValueError("슬라이드 구조화 결과가 비어 있습니다.")

    return slides
