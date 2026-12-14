#!/usr/bin/env python3
"""PDF 주소 → 텍스트 추출 — 인터넷에 올라간 PDF 의 본문 텍스트를 추출해 .txt 로 저장하고 쪽수·글자 수를 정리합니다."""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from apick_lib.engine import main  # noqa: E402


def run():
    with open(os.path.join(HERE, "recipe.json"), encoding="utf-8") as fh:
        recipe = json.load(fh)
    return main(recipe, sys.argv[1:])


if __name__ == "__main__":
    sys.exit(run())
