# 실제 오류·해결 기록

강준권 · 2026-12-17 KST · 서울 `ap-northeast-2`

## CloudShell이 계정 확인 대기 상태에서 열리지 않음

서울 CloudShell에서 환경을 만들 수 없으며 AWS 계정 확인이 진행 중이라는 안내가 나왔습니다. 같은 프로젝트의 CloudFormation과 외부 SSH를 사용해 서울 서버를 만들고 접속했습니다. CloudShell 자체의 계정 확인은 완료 여부를 검증하지 못했습니다.

## AWS Bedrock 호출 거부

서버에서 STS 역할 확인과 외부 HTTPS 200은 성공했습니다. 서울의 Titan Text Embeddings V2 모델 하나만 허용한 실습 역할로 `InvokeModel`을 두 번 요청했고, AWS는 두 번 모두 `ValidationException: Operation not allowed`를 반환했습니다.

이후 같은 실습 계정의 서울 리전 Bedrock 모델 카탈로그와 Service Quotas를 대조했습니다. 모델은 서울에서 리전 내 호출을 지원했고, 계정의 적용 한도는 다음과 같았습니다.

| Amazon Titan Text Embeddings V2 온디맨드 | 계정 적용값 | AWS 기본값 | 조정 가능 여부 |
| --- | ---: | ---: | --- |
| 분당 요청 | 0 | 6,000 | 조정 불가 |
| 분당 토큰 | 0 | 300,000 | 조정 불가 |

계정 적용값이 0이므로 이 구성으로는 모델을 호출할 수 없습니다. Service Quotas에서는 적용값이 0으로 설정된 사유를 보여주지 않았습니다. CloudShell의 계정 확인 대기 메시지는 별도 증상으로 기록했습니다.

Gemini API를 사용하는 경우에도 서울 EC2에서 실제 HTTP 2xx와 답변 본문을 함께 확인해야 AI 연결 성공으로 기록할 수 있습니다. [AWS 모델 지원 리전 안내](https://docs.aws.amazon.com/bedrock/latest/userguide/models-region-compatibility.html)
