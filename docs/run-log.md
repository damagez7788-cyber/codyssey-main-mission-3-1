# 클라우드 인스턴스 및 AI API 실행 기록

2026-12-18 00:56:42 KST, 서울 `ap-northeast-2` EC2 `i-0cc498d3ed15eb4f3`에서 `gemini-3.1-flash-lite` 호출에 성공했습니다. HTTP 200, 종료 사유 STOP, 답변은 “웹 서버는 클라이언트의 요청을 받아 웹 페이지나 데이터를 전달하는 역할을 합니다.”입니다. 키는 SSH 표준 입력을 거쳐 서버에서 `AI_API_KEY` 환경변수로 사용했습니다.

- [최종 실제 응답 및 정리 기록](../seoul-gemini-verified.md)
- [첫 서울 실습에서 SSH와 내부 HTTP 200을 확인한 기록](../run-log.md)

AWS 접속은 Builder ID 프로젝트 세션을 이용했습니다. 별도 IAM 사용자 콘솔 로그인 및 사용자 ARN, SSH 키 사전 권한 출력은 이번 실습 기록에서 확인되지 않습니다. 최종 실습은 키페어 `codyssey-3-1-final-seoul`과 SSH 22/tcp 단일 IPv4 `/32` 허용을 사용했습니다. 실습 키는 로컬 임시 폴더에 보관 후 삭제했습니다.
