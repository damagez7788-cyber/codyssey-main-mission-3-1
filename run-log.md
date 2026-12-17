# AWS 실제 실행 기록

강준권 · 서울 `ap-northeast-2`

## 최신 재검증 · 2026-12-18 02:26~02:39 KST

| 검사 | 실제 결과 |
| --- | --- |
| AWS 콘솔 로그인 | 초기 Builder ID의 프로젝트 역할 `AccountFullAccessRole` 이후 실습 전용 IAM 사용자 `codyssey-mission31-audit`로 별도 로그인. 계정 접근 주체를 구분해 확인하기 위해 사용자 ARN `arn:aws:iam::********8103:user/codyssey-mission31-audit`를 IAM 콘솔에서 확인하고 02:26 KST CloudTrail 기록의 사용자 이름을 대조했습니다. EC2 생성·삭제는 프로젝트 역할이 시작한 CloudFormation에서 수행했습니다. |
| SSH | 서울 `ap-northeast-2` EC2 `i-09bceb320ba80fb86`에 접속해 `whoami` 결과 `ec2-user`를 확인했습니다. 키페어 `codyssey-mission31-audit-seoul`의 개인키는 `mission3-1-local-verification/audit-seoul-ssh`에 임시 보관했고, 접속 전 Windows ACL에서 현재 계정 1개만 허용되고 상속이 꺼진 것을 확인했습니다. SSH TCP 22는 검증 PC의 IPv4 한 개(`/32`)만 허용했습니다. |
| 내부 웹서버 | 같은 EC2에서 `curl -siS --max-time 6 http://127.0.0.1/health` → `HTTP/1.1 200 OK`, `healthy`. 내부 Nginx의 응답을 확인했습니다. |
| 인증된 AI 요청 | 같은 EC2에서 Gemini POST → `HTTP_STATUS=200`, `finishReason=STOP`, 한국어 답변 수신. |

CloudShell은 계정 확인 오류가 떠 IAM 사용자 세션의 `aws sts get-caller-identity` 직접 출력은 확보하지 못했습니다.

[최신 IAM 로그인과 SSH·HTTP 실행 출력](docs/run-log.md#2026-12-18-전용-iam-사용자와-동일-ec2-재검증) · [동일 자원 정리와 청구 조회](docs/cleanup-checklist.md#전용-사용자-재검증-정리와-과금-확인)

## 이전 실습 기록 · 2026-12-17 및 2026-12-18 00:56 KST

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
| 서울 EC2에서 실제 AI 응답 | 12월 17일 저녁에는 인증된 응답을 확보하지 못했습니다. 12월 18일 00:56 KST와 02:39 KST에 인증된 호출과 실제 답변을 확인했습니다. |
| 재검증 자원 정리 | EC2 종료와 부팅 디스크 삭제를 AWS 콘솔에서 확인했습니다. 스택은 22:50:04 KST에 삭제 완료되었습니다. [정리 확인](cleanup-checklist.md#gemini-재검증-자원-정리) |

입력 창은 키를 화면에서 가리고, SSH를 이용한 원격 실행에서는 키를 표준 입력으로 전달합니다. 제출 기록에는 키와 실습 접속 IP를 넣지 않습니다.


## 최종 실행 명령과 확인된 결과

첫 실습(12-17)의 목적은 설치와 HTTP 응답을 확인하는 것이었습니다. Amazon Linux 2023은 AWS가 제공한 AMI를 사용했고, Nginx는 별도 애플리케이션 없이 상태 경로 하나를 서비스할 수 있어 선택했습니다. CloudFormation 사용자 데이터에서 `dnf install -y nginx python3`와 `systemctl enable --now nginx`를 사용했습니다. 접속한 서버에서 Nginx 상태가 `active`였고, 내부 HTTP 검사 `curl -i http://127.0.0.1/health`의 응답은 상태 코드 200이었습니다. 같은 실습 외부 점검은 PowerShell HTTP 클라이언트로 확인했습니다.

이전 Gemini 실습(12-18 00:56:42 KST)은 EC2 `i-0cc498d3ed15eb4f3`에서 Gemini를 확인했습니다. IMDSv2의 실제 리전은 서울 `ap-northeast-2`였습니다. SSH 계정은 `ec2-user`입니다. SSH 인바운드 22/tcp는 검증 PC의 IPv4 한 개(/32)로 제한했습니다. 키페어는 `codyssey-3-1-final-seoul`이었습니다. 개인키는 작업 PC의 `mission3-1-local-verification/final-seoul-ssh` 상대 경로에 임시 보관했고 검증 후 삭제했습니다. 개인키를 잃으면 등록된 공개키와 짝이 맞는 인증을 할 수 없어 같은 방식의 SSH 로그인이 실패합니다. [AWS 키페어 안내](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-key-pairs.html)

### 실제 Gemini 요청 1건

- 메서드와 경로 · `POST https://generativelanguage.googleapis.com/v1beta/models/gemini-3.1-flash-lite:generateContent`
- 요청 본문 · `{"contents":[{"parts":[{"text":"Reply with one short Korean sentence explaining what a web server does."}]}]}`
- 실행 · `python3 call_ai.py --provider gemini --model gemini-3.1-flash-lite --out <임시경로>/response.txt`
- 인증 · 마스킹된 Windows 입력창에서 키를 받은 뒤 SSH 표준 입력으로 넘겼습니다. 서버에서는 자식 Python 프로세스의 `AI_API_KEY` 환경변수에만 주입하고, API 요청의 `x-goog-api-key` 헤더로 전달했습니다. 문서 표기 예시는 `AI_API_KEY=[REDACTED]`입니다. 이 텍스트는 마스킹 방식 설명입니다.
- 응답 · `HTTP_STATUS=200`, 모델 `gemini-3.1-flash-lite`, 종료 사유 `STOP`. 실제 답변은 “웹 서버는 클라이언트의 요청을 받아 웹 페이지나 데이터를 전달하는 역할을 합니다.”였습니다. [응답 본문 발췌](docs/gemini-response-excerpt.txt)

환경변수 주입은 실행하는 프로세스로 범위를 제한합니다. 코드, Git 이력, 셸 명령줄, 실행 로그와 화면 캡처에 실키를 남기지 않습니다. .env 파일을 쓰는 환경에서는 저장소 제외와 파일 읽기 권한을 별도로 관리해야 합니다. 키가 노출되면 해당 키를 폐기·교체하고 서비스 사용 이력을 확인합니다.

### 콘솔의 실제 접근 방식

이전 실습에서는 Builder ID의 프로젝트 역할 세션으로 AWS 콘솔에 접근했습니다. OS 계정 `ec2-user`는 SSH로 접속할 때 쓰는 서버 사용자이고, IAM 사용자는 AWS 콘솔에 로그인할 때 쓰는 계정입니다. 최초 Bedrock 검증에서 실행한 STS는 당시 EC2에 연결한 역할을 반환했습니다. 이후 전용 사용자의 AWS 콘솔 로그인과 SSH 키 사전 권한은 위 02:26~02:39 KST 최신 재검증에서 확인했습니다. [00:56 KST 성공 및 정리 기록](seoul-gemini-verified.md)


## 2차 평가 후 확인한 세션, SSH 출력 및 HTTP 확인 범위

전용 IAM 사용자 생성 전 조회에서는 AWS 서울 콘솔의 계정 표시 `New Project (********8103)`, `AccountFullAccessRole` 역할 세션, IAM 사용자 0명을 확인했습니다. 뒤이어 전용 사용자를 만들어 별도 로그인했으며, 최신 IAM 사용자 증빙은 문서 첫 부분에 있습니다.

00:56 KST 실습의 EC2 `i-0cc498d3ed15eb4f3`에 사용한 키페어는 `codyssey-3-1-final-seoul`이며 개인키는 작업 PC의 `mission3-1-local-verification/final-seoul-ssh`에 임시 보관 후 삭제했습니다. 접속 직후 실행한 `whoami && python3 --version && lsblk -ndo NAME,SERIAL,SIZE` 출력은 아래와 같습니다.

```text
ec2-user
Python 3.9.25
nvme0n1 vol00278e6ebff528ab8   8G
```

| HTTP 200을 받은 검사 | 확인된 범위 | 그 검사로 확인할 수 없는 범위 |
| --- | --- | --- |
| 첫 EC2 내부 `/health` | 해당 EC2 내부의 Nginx가 요청을 처리함 | 이 내부 요청만으로 외부 서비스 공개 도달 여부를 판단할 수 없음. 별도 외부 확인은 3-2 기록에 있음 |
| 첫 EC2에서 외부 HTTPS | 인스턴스에서 외부 네트워크로 HTTPS 요청을 보낼 수 있음 | 모델 추론 권한, AI 인증 및 AI 답변을 보장하지 않음 |
| 00:56 KST 서울 EC2에서 Gemini POST | 환경변수로 전달한 키로 Gemini API 인증 및 모델 답변 1건 성공. HTTP 200, `STOP` | Bedrock 권한이나 별도 IAM 사용자 로그인은 이 응답으로 확인할 수 없음. 기존 Bedrock은 오류 반환 |
