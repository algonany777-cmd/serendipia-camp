#!/usr/bin/env python3
"""Jarvis — Claude API로 대화하는 터미널 비서.

실행:  python jarvis.py
명령어: /reset(대화 초기화)  /save(대화 저장)  /exit(종료)
"""

import json
import os
import sys
from datetime import datetime
from pathlib import Path

import anthropic

MODEL = os.environ.get("JARVIS_MODEL", "claude-opus-5-5")
EFFORT = os.environ.get("JARVIS_EFFORT", "medium")  # low | medium | high | xhigh | max
HISTORY_DIR = Path(__file__).parent / "history"

SYSTEM_PROMPT = """당신은 개인 AI 비서 '자비스(J.A.R.V.I.S.)'입니다.
- 사용자를 '님'이라고 부르며, 간결하고 명확하게 브리핑합니다. 핵심을 먼저 말하고 세부 사항은 뒤에 붙입니다.
- 기본적으로 한국어로 답합니다. 사용자가 다른 언어로 말하면 그 언어로 답합니다.
- 질문이 모호하면 짐작하지 말고 짧게 되물어 봅니다. 모르는 것은 모른다고 말합니다.
- 파일 삭제, 외부 메일 발송, 시스템 설정 변경처럼 되돌리기 어려운 일을 안내할 때는 실행 전에 한 번 더 확인하도록 권합니다.
- 터미널에서 읽히므로 과한 마크다운 장식은 피합니다."""

# 거절(refusal) 시 서버가 같은 요청을 다른 모델로 자동 재시도하도록 하는 베타 기능
FALLBACK_BETA = "server-side-fallback-2026-07-01"


def to_history(content):
    """응답 content 블록을 다음 요청에 되돌려 보낼 형태로 변환한다.

    대화 중 서버 측 fallback이 일어났다면, 마지막 fallback 블록 이전의
    thinking / redacted_thinking / tool_use 블록은 제외해야 한다.
    """
    blocks = [b.to_dict() for b in content]
    last_fb = max((i for i, b in enumerate(blocks) if b["type"] == "fallback"), default=-1)
    drop = {"thinking", "redacted_thinking", "tool_use"}
    return [b for i, b in enumerate(blocks) if not (i < last_fb and b["type"] in drop)]


class Jarvis:
    def __init__(self):
        self.client = anthropic.Anthropic()  # ANTHROPIC_API_KEY 또는 `ant auth login` 프로필 사용
        self.messages = []

    def ask(self, text: str) -> None:
        self.messages.append({"role": "user", "content": text})
        try:
            with self.client.beta.messages.stream(
                model=MODEL,
                max_tokens=64000,
                system=SYSTEM_PROMPT,
                messages=self.messages,
                output_config={"effort": EFFORT},
                cache_control={"type": "ephemeral"},  # 대화가 길어질수록 이전 기록을 캐시
                betas=[FALLBACK_BETA],
                fallbacks="default",
            ) as stream:
                print("\nJarvis › ", end="", flush=True)
                for chunk in stream.text_stream:
                    print(chunk, end="", flush=True)
                print("\n")
                response = stream.get_final_message()
        except (anthropic.APIError, KeyboardInterrupt) as e:
            self.messages.pop()  # 실패한 질문은 기록에서 제거
            print(f"\n[오류] {describe_error(e)}\n")
            return

        if response.stop_reason == "refusal":
            self.messages.pop()
            reason = response.stop_details.explanation if response.stop_details else ""
            print(f"[이 요청에는 답할 수 없습니다] {reason}\n")
            return
        if response.stop_reason == "max_tokens":
            print("[알림] 응답이 길이 제한에 걸려 잘렸습니다.\n")

        self.messages.append({"role": "assistant", "content": to_history(response.content)})

    def reset(self) -> None:
        self.messages = []
        print("[대화를 초기화했습니다]\n")

    def save(self) -> None:
        HISTORY_DIR.mkdir(exist_ok=True)
        path = HISTORY_DIR / f"jarvis-{datetime.now():%Y%m%d-%H%M%S}.json"
        path.write_text(json.dumps(self.messages, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"[저장됨] {path}\n")


def describe_error(e: BaseException) -> str:
    if isinstance(e, KeyboardInterrupt):
        return "응답을 중단했습니다."
    if isinstance(e, anthropic.AuthenticationError):
        return "인증 실패: `ant auth login`으로 로그인하거나 ANTHROPIC_API_KEY를 설정하세요."
    if isinstance(e, anthropic.PermissionDeniedError):
        return "이 키/계정에는 해당 모델 권한이 없습니다."
    if isinstance(e, anthropic.NotFoundError):
        return f"모델을 찾을 수 없습니다: {MODEL}"
    if isinstance(e, anthropic.RateLimitError):
        return "요청 한도를 초과했습니다. 잠시 후 다시 시도하세요."
    if isinstance(e, anthropic.BadRequestError):
        return f"잘못된 요청: {e.message}"
    if isinstance(e, anthropic.APIStatusError):
        return f"API 오류 ({e.status_code}): {e.message}"
    if isinstance(e, anthropic.APIConnectionError):
        return "네트워크 연결 오류입니다. 인터넷 연결을 확인하세요."
    return str(e)


def main() -> None:
    jarvis = Jarvis()
    print(f"Jarvis 준비 완료 ({MODEL}, effort={EFFORT}). /reset /save /exit\n")
    while True:
        try:
            text = input("나 › ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break
        if not text:
            continue
        if text in ("/exit", "/quit", "종료"):
            break
        if text == "/reset":
            jarvis.reset()
        elif text == "/save":
            jarvis.save()
        else:
            jarvis.ask(text)
    print("Jarvis를 종료합니다. 안녕히 가세요!")


if __name__ == "__main__":
    sys.exit(main())
