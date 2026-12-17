# AWS 실제 실행 기록

강준권 · 2026-12-17 KST · 서울 `ap-northeast-2`

## 실제로 확인한 결과

| 검사 | 결과 |
| --- | --- |
| 로그인 및 권한 | Builder ID의 실습 프로젝트 세션에서 CloudFormation 사용. 서버에서 STS는 EC2에 부여한 제한 역할을 반환 |
| EC2 및 EBS | `i-0234c0225a2fa1970`, Amazon Linux 2023.12.20261215, t3.micro, ap-northeast-2b. 부팅 볼륨 `vol-05d64e9028c09d692`, gp3 8GiB, 암호화 |
| SSH | 기존 실습 계정의 임시 키로 `ec2-user` 접속. 인스턴스 메타데이터의 리전은 `ap-northeast-2` |
| 웹서버 | Nginx active, 서버 내부 `/health` 200, 서버에서 외부 HTTPS 200 |
| AI 호출 | 같은 EC2에서 Bedrock Titan Text Embeddings V2를 서울로 2회 요청. 두 번 모두 `ValidationException: Operation not allowed`. 성공 응답 미확보 |
| 감사 기록 | CloudTrail `RunInstances` 20:44:44, `TerminateInstances` 20:49:11 KST. 대상 EC2는 종료됨 |
| 정리 | CloudFormation 스택 삭제 20:50:04 KST 완료. EC2 볼륨 목록에서 부팅 EBS 삭제 확인 |

관리 계정 활성 크레딧은 실습 전 US$120.00이었고 실습 프로젝트와 공유 상태였습니다. AWS에서 크레딧 적용 대상인 EC2, VPC, S3, Bedrock을 확인했습니다. 실제 청구 차감은 청구 자료에 집계된 뒤 확인합니다.

CloudShell은 계정 확인 진행 중 오류를 표시했습니다. 기존 로컬 실행 계획의 OpenAI 키 대신 EC2에 한 모델 호출 권한만 있는 IAM 역할을 붙여 AWS Bedrock으로 검증했습니다. 키·토큰·개인 IP는 기록에서 제외했습니다. 원본 OpenAI 호출 예제는 별도로 사용할 수 있습니다.

## 이후 호출 제한 확인

서울 Service Quotas에서 Titan Text Embeddings V2의 계정 적용 한도가 분당 요청 0건, 분당 토큰 0개임을 확인했습니다. 모델의 서울 리전 내 지원 여부와 적용 한도를 대조했습니다. [오류 상세](troubleshooting.md#aws-bedrock-호출-거부)

## Gemini 전환 확인

| 확인 | 실제 결과 |
| --- | --- |
| Windows PC에서 API 호출 | 21:47:57 KST, `gemini-3.1-flash-lite`, HTTP 200, `finishReason=STOP`. 답변은 “웹 서버는 웹 브라우저의 요청을 받아 웹 페이지를 전달하는 역할을 합니다.” |
| 서울 EC2 구성 | CloudFormation `codyssey-3-1-gemini-lab` 21:54:41 KST 생성 완료. t3.micro `i-031a727286c99a231`, `ap-northeast-2a`, 부팅 디스크 암호화 gp3 8 GiB, SSH `ec2-user`, Python 3.9.25 |
| 서울 EC2에서 전송 경로 확인 | IMDSv2에서 서울 리전과 인스턴스 ID를 확인했습니다. 연결 검증용 테스트 값으로 Gemini API의 HTTP 400 응답을 받아 서울 서버에서 Google API까지 닿는 것을 확인했습니다. |
| 서울 EC2에서 실제 AI 응답 | 인증된 호출의 응답 기록을 확보하지 못했습니다. 서울 서버에서 실제 답변을 수신하는 검증은 남아 있습니다. |
| 재검증 자원 정리 | EC2 종료와 부팅 디스크 삭제를 AWS 콘솔에서 확인했습니다. 스택은 22:50:04 KST에 삭제 완료되었습니다. [정리 확인](cleanup-checklist.md#gemini-재검증-자원-정리) |

입력 창은 키를 화면에서 가리고, SSH를 이용한 원격 실행에서는 키를 표준 입력으로 전달합니다. 제출 기록에는 키와 실습 접속 IP를 넣지 않습니다.
