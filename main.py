import argparse
import os
import sys

from file_parser import parse_file
from ai import structure_to_slides
from generator import generate_pptx


def main():
    parser = argparse.ArgumentParser(
        description="문서(PDF/DOCX)를 PPT로 자동 변환합니다.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
예시:
  python main.py report.pdf
  python main.py document.docx -o output.pptx
        """,
    )
    parser.add_argument("input", help="입력 파일 경로 (PDF 또는 DOCX)")
    parser.add_argument(
        "-o", "--output", help="출력 PPTX 파일 경로 (기본값: 입력파일명.pptx)", default=None
    )
    args = parser.parse_args()

    if not os.path.exists(args.input):
        print(f"[오류] 파일을 찾을 수 없습니다: {args.input}")
        sys.exit(1)

    if not os.environ.get("ANTHROPIC_API_KEY"):
        print("[오류] ANTHROPIC_API_KEY 환경변수가 설정되지 않았습니다.")
        sys.exit(1)

    output_path = args.output or os.path.splitext(args.input)[0] + ".pptx"

    print(f"[1/3] 문서 파싱 중... ({args.input})")
    text = parse_file(args.input)
    print(f"      추출된 텍스트: {len(text)}자")

    print("[2/3] AI로 슬라이드 구조화 중...")
    slides = structure_to_slides(text)
    print(f"      생성된 슬라이드: {len(slides)}개")

    print(f"[3/3] PPTX 생성 중... -> {output_path}")
    generate_pptx(slides, output_path)

    print(f"\n완료! 저장 위치: {output_path}")


if __name__ == "__main__":
    main()
