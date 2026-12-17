# 실습 오류 및 조치 기록

| 실제 오류 | 확인한 원인 또는 단서 | 조치와 결과 |
| --- | --- | --- |
| AWS CloudShell 환경 생성 시 계정 확인 진행 중 | 서울 CloudShell 세션을 열지 못했습니다 | 서울 CloudFormation과 SSH로 실습 EC2 구성 및 접속 확인 |
| AWS Bedrock `ValidationException: Operation not allowed` | 서울 Titan Text Embeddings V2의 계정 적용 한도가 분당 요청 0건, 분당 토큰 0개였습니다 | Gemini 호출 옵션을 사용해 서울 EC2에서 HTTP 200과 실제 답변 확인 |
| Gemini HTTP 401 `ACCESS_TOKEN_TYPE_UNSUPPORTED` | 첫 PC 검증에서 발생. 오류만으로 키 거부의 세부 사유는 확정할 수 없습니다 | 같은 무료 프로젝트 키를 다시 입력해 PC HTTP 200 확인. 이후 서울 EC2에서도 인증하고 HTTP 200 확인 |

[기존 오류 상세](../troubleshooting.md) · [최종 응답](../seoul-gemini-verified.md)
