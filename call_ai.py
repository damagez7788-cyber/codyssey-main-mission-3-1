"""서울 EC2에서 AI API에 요청하고 HTTP 상태와 응답을 기록합니다."""

import argparse
import json
import os
import re
import sys
from pathlib import Path
from urllib import error, request


PROMPT = "Reply with one short Korean sentence explaining what a web server does."


class NoRedirect(request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        raise ValueError("API 리다이렉트를 차단했습니다.")


def build_request(provider, model, key):
    headers = {"Content-Type": "application/json"}
    if provider == "gemini":
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
        headers["x-goog-api-key"] = key
        payload = {"contents": [{"parts": [{"text": PROMPT}]}]}
    else:
        url = "https://api.openai.com/v1/chat/completions"
        headers["Authorization"] = f"Bearer {key}"
        payload = {
            "model": model,
            "max_completion_tokens": 80,
            "messages": [{"role": "user", "content": PROMPT}],
        }

    return request.Request(
        url, data=json.dumps(payload).encode("utf-8"), headers=headers, method="POST"
    )


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--provider", choices=("openai", "gemini"), default="openai")
    parser.add_argument("--model", required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()

    key = os.getenv("AI_API_KEY", "").strip()
    if not key:
        parser.error("AI_API_KEY 환경변수가 필요합니다. 키는 로그에 적지 마세요.")
    if args.provider == "gemini" and not re.fullmatch(r"[A-Za-z0-9._-]+", args.model):
        parser.error("Gemini 모델 이름만 지정하세요. models/는 생략합니다.")
    if args.out.exists():
        parser.error("출력 파일이 이미 있습니다. 다른 경로를 지정하세요.")

    try:
        api_request = build_request(args.provider, args.model, key)
        try:
            response = request.build_opener(NoRedirect).open(api_request, timeout=30)
        except error.HTTPError as failure:
            response = failure
        with response:
            status = response.status
            body = response.read(262144).decode("utf-8", errors="replace")

        with args.out.open("x", encoding="utf-8") as output:
            output.write(f"HTTP_STATUS={status}\n{body.replace(key, '[REDACTED]')}")
    except (OSError, ValueError):
        print("연결 또는 응답 기록에 실패했습니다.", file=sys.stderr)
        return 1

    print(f"HTTP {status}. 응답 저장: {args.out}")
    return 0 if 200 <= status < 300 else 1


if __name__ == "__main__":
    sys.exit(main())
