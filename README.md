# AWS 작업 공간과 실제 AI 연결

강준권 · 본과정 3-1.

## 최신 IAM 로그인과 SSH 증빙

2026-12-18 02:26~02:39 KST, 서울 `ap-northeast-2`에서 전용 IAM 계정으로 콘솔에 로그인하고 실습 서버에 SSH로 접속했습니다.

- **AWS 콘솔 로그인** · 초기 실습의 `AccountFullAccessRole` 프로젝트 역할에서 실습 전용 IAM 사용자 `codyssey-mission31-audit`로 별도 로그인했습니다. 계정 접근 주체를 명확히 확인하기 위해서입니다. AWS IAM 콘솔에 표시된 ARN은 `arn:aws:iam::********8103:user/codyssey-mission31-audit`이며, 02:26 KST CloudTrail 기록에서 같은 사용자 이름을 확인했습니다. EC2 생성과 삭제는 프로젝트 역할이 시작한 CloudFormation에서 수행했습니다. CloudShell의 계정 확인 오류로 IAM 사용자 세션의 STS 명령 출력은 확보하지 못했습니다.
- **SSH 서버 접속** · 키페어 `codyssey-mission31-audit-seoul`의 개인키를 작업 PC의 `mission3-1-local-verification/audit-seoul-ssh`에 임시 보관했습니다. SSH 전에 Windows 파일 권한이 현재 계정 1개에만 부여되고 상속이 꺼진 것을 확인했습니다. 접속 허용은 검증 PC의 공인 IPv4 하나(`/32`)로 제한했고, 서울 EC2 `i-09bceb320ba80fb86`에서 `whoami` 결과 `ec2-user`를 확인했습니다.
- **같은 서버의 두 HTTP 응답** · 내부 Nginx `/health`는 HTTP 200과 `healthy`를 반환했습니다. 같은 EC2에서 보낸 Gemini 요청도 HTTP 200과 실제 한국어 답변을 반환했습니다.

[IAM 로그인·SSH·HTTP 원문](docs/run-log.md#2026-12-18-전용-iam-사용자와-동일-ec2-재검증) · [서버·디스크·실습 IAM 사용자 삭제 기록](docs/cleanup-checklist.md#전용-사용자-재검증-정리와-과금-확인)

## 사전평가에서 지적한 항목의 확인 위치

| 항목 | 확인할 증빙 |
| --- | --- |
| 1 · IAM 사용자와 SSH | 같은 실행 기록에 IAM 콘솔 ARN, 키 보관 경로와 파일 권한, 실제 SSH 명령의 `ec2-user` 출력을 모았습니다. [실행 기록](docs/run-log.md#2026-12-18-전용-iam-사용자와-동일-ec2-재검증) |
| 4 · 실제 과금 시작 시각 | 실습 계정 청구서에서 서울 EC2 0.95시간, EBS gp3 0.01 GB-Month, 공인 IPv4 0.97시간을 확인했습니다. 계정의 CUR·시간별 조회 권한 제한으로 자원별 실제 청구 시작 시각은 미확인입니다. [청구 재조회](docs/cleanup-checklist.md#자원별-청구-시작-시각-재조회) |
| 6 · 정리 누락 확인 | EC2·EBS·네트워크·키페어·S3·IAM의 삭제 결과를 대조했습니다. [삭제 후 최종 누락 확인](docs/cleanup-checklist.md#삭제-후-최종-누락-확인) |
| 9 · 계정 전환과 이유 | 같은 실습 계정에서 프로젝트 역할과 전용 IAM 사용자의 로그인 표시, 전환 이유를 정리했습니다. [전환 기록](docs/run-log.md#콘솔-접속-주체와-실습-권한) |
| 13 · HTTP 200의 확인 범위 | 내부 Nginx와 Gemini 요청의 목적과 확인 범위가 각각 표시됩니다. [HTTP 200 비교](docs/run-log.md#http-200의-확인-범위) |

## 과제 목표와 확인 위치

실행과 정리 결과는 실행 기록 및 점검표에서, AI 요청 처리 과정은 호출 코드에서 확인할 수 있습니다.

### 1. 서울 리전에 실습용 작업 공간 마련하기

EC2는 AWS에서 빌려 쓰는 컴퓨터이고 EBS는 그 컴퓨터에 연결하는 디스크입니다. 서울 리전에서 EC2를 만들고 SSH로 접속했습니다. 서버 내부에서 Nginx의 `/health` 응답이 HTTP 200임을 확인했습니다.

**평가자에게 보여줄 곳**

실행 기록에서 AWS IAM 로그인과 리전을 확인한 뒤 SSH 접속 결과와 Nginx 상태 확인을 보여줍니다. [실행 기록](docs/run-log.md#2026-12-18-전용-iam-사용자와-동일-ec2-재검증)

### 2. 클라우드에서 AI API 요청하기

서버에서 Python 프로그램으로 AI API에 요청하고 응답을 기록할 수 있게 준비했습니다. API 키는 실행할 때 환경변수로 전달합니다.

**평가자에게 보여줄 곳**

Gemini 요청과 한국어 응답을 먼저 보여주고, 코드에서 API 키를 환경변수로 읽고 HTTP 상태를 기록하는 부분을 확인합니다. 12월 17일의 Bedrock 호출 제한도 별도로 기록했습니다. [Gemini 실행 출력](docs/run-log.md#같은-ec2의-gemini-요청과-응답) · [AI 호출 코드](call_ai.py) · [Bedrock 오류 기록](troubleshooting.md#aws-bedrock-호출-거부)

### 3. 실습 자원 정리 확인하기

사용한 서버를 종료하고 부팅 디스크가 삭제됐음을 AWS에서 확인했습니다. 생성과 삭제를 확인한 기록을 남겼습니다.

**평가자에게 보여줄 곳**

정리 점검표에서 같은 서버·디스크·실습 IAM 사용자와 관련 자원을 삭제한 뒤 재조회한 결과를 보여줍니다. 청구 콘솔의 월간 조회 합계와 개별 자원의 과금 시작 시각도 구분해 기록했습니다. [정리·청구 점검표](docs/cleanup-checklist.md#전용-사용자-재검증-정리와-과금-확인)

## 실행 전 확정할 것

- 본인 AWS 계정의 루트 MFA, IAM 일반 사용자, 무료/유료 플랜 및 예산 알림 상태를 확인합니다. 루트로 실습하지 않습니다.
- 서울 ap-northeast-2, EC2 t3.micro 1대, EBS 8GiB, 실제 필요한 SG와 키페어만 사용합니다. 무료라고 가정하지 않으며 EC2·EBS·공인 IPv4 비용을 확인하고 사용 기간·한도를 승인받은 뒤 생성합니다.
- 키페어 생성 시 이름·저장 위치·시각을 기록하고 개인키는 소유자만 읽게 보관합니다. 저장소에 올리지 않습니다.
- 다른 서비스가 쓰는 서버·키·권한·네트워크는 변경하지 않습니다. API 호출은 계정 비용이 발생할 수 있습니다.

## 검증 순서

1. 전용 IAM 사용자로 로그인한 뒤 IAM 콘솔에서 사용자 ARN을 확인하고 CloudTrail에서 활동의 사용자 이름을 대조합니다. CloudShell을 사용할 수 있는 경우 `aws sts get-caller-identity --region ap-northeast-2`로 현재 권한 주체를 추가 확인합니다. 이번 재실습은 IAM 콘솔과 CloudTrail로 확인했습니다.
2. 인스턴스를 만들고 내 IP/32에만 SSH를 열어 실제로 접속합니다. 3-2의 새 학습용 VPC 템플릿을 함께 쓸 수 있지만 각 미션의 증거를 구분합니다.
3. 서버 안에서 `whoami`, OS 확인, Nginx 실행과 `curl -i http://127.0.0.1/health`의 실제 HTTP 200을 기록합니다. 200은 서버가 요청을 처리했다는 뜻입니다.
4. EC2에서 셸 명령 추적을 끈 뒤 `read -rs AI_API_KEY`로 키를 화면에 표시하지 않고 입력하고, `export AI_API_KEY`를 실행합니다. OpenAI는 `python3 call_ai.py --model 모델이름 --out ai-response.txt`를 실행합니다. Gemini는 `python3 call_ai.py --provider gemini --model 모델이름 --out ai-response.txt`를 실행합니다. 각 계정에서 활성화된 모델을 지정합니다. 호출 결과에는 HTTP 상태와 응답 본문이 기록됩니다.
5. 응답 확인 후 `unset AI_API_KEY`로 현재 셸 변수를 지웁니다. shell history·스크립트·환경 파일에 키를 직접 적지 않았는지 확인합니다.
6. 생성한 EC2·EBS·키페어·SG·공인 IPv4의 ID와 생성/정리 시각을 체크리스트에 기록합니다. 실제 AWS 정리 후 CloudTrail의 RunInstances·TerminateInstances 이벤트를 확인합니다. 로그 지연이 있으면 재확인 시각도 남깁니다.

## 제출 문서

[실행 기록](docs/run-log.md) · [자원 정리와 과금 조회](docs/cleanup-checklist.md) · [오류와 해결 과정](docs/troubleshooting.md) · [초기 실습 기록](run-log.md)

`call_ai.py`는 HTTP 응답을 기록하고 인증 헤더와 API 키는 출력에서 제외합니다. 공개 기록에서 AWS 계정 번호, 실습 접속 IP와 키 값은 가렸습니다.
