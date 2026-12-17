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

AWS는 이 오류와 0으로 표시되는 적용 한도를 계정 제한의 징후로 안내합니다. [AWS 호출 오류 안내](https://www.repost.aws/knowledge-center/bedrock-invokemodel-api-error) · [AWS 모델 지원 리전 안내](https://docs.aws.amazon.com/bedrock/latest/userguide/models-region-compatibility.html)

## Gemini API 인증 확인

첫 PC 요청은 HTTP 401 `ACCESS_TOKEN_TYPE_UNSUPPORTED`를 반환했습니다. 기존 무료 프로젝트의 키를 입력 창에 다시 붙여넣은 다음, 같은 호출 코드와 모델로 재시도해 HTTP 200과 답변 본문을 확인했습니다. 첫 요청의 인증 실패 원인은 응답만으로 확정할 수 없습니다.
