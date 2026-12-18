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

서울 리전에서 콘솔 로그인부터 서버 접속, 웹 응답, AI 요청, 자원 정리까지 확인한 과정입니다. 2026년 12월 18일 재검증 기록을 중심으로 읽습니다. 서버와 임시 계정은 삭제했으므로 아래 기록으로 결과를 확인할 수 있습니다.

### 1. 실습용 IAM 사용자로 로그인하고 서울 리전 선택하기

**IAM 사용자**는 실습에 필요한 권한을 따로 부여할 수 있는 AWS 사용자입니다. 루트 계정의 권한은 매우 넓어 일상 실습과 구분했습니다. **리전**은 서버를 둘 지역입니다. 로그인한 뒤 콘솔 오른쪽 위에서 아시아 태평양(서울)을 고르고 지역 코드가 `ap-northeast-2`인지 확인합니다.

**구현 내용 및 확인 방법**

실습 프로젝트 역할에서 전용 사용자로 다시 로그인한 기록을 열어 사용자 이름과 ARN(사용자를 구분하는 식별자)을 확인합니다. CloudTrail 활동 기록의 사용자와 대조합니다. 실제 서버 생성·삭제는 프로젝트 역할로 시작한 CloudFormation이 담당했습니다.

**관련 소스코드**

- [로그인 주체와 권한 · `docs/run-log.md` 7~12줄](https://github.com/damagez7788-cyber/codyssey-main-mission-3-1/blob/main/docs/run-log.md?plain=1#L7-L12)
- [실습 서버의 지역 · `docs/run-log.md` 14~18줄](https://github.com/damagez7788-cyber/codyssey-main-mission-3-1/blob/main/docs/run-log.md?plain=1#L14-L18)

### 2. EC2를 만들고 키페어로 원격 접속하기

**EC2**는 AWS에서 빌려 쓰는 컴퓨터입니다. 서울에서 운영체제와 서버 크기를 정하고 부팅 디스크와 키페어를 지정합니다. 키페어 중 공개키는 서버가 접속자를 확인할 때 쓰고 개인키는 내 PC에 보관합니다. 개인키를 잃으면 그 키로는 다시 접속할 수 없습니다.

**구현 내용 및 확인 방법**

접속을 허용한 PC 한 곳과 개인키 파일 권한을 먼저 확인합니다. SSH는 원격으로 명령을 실행하는 접속 방식입니다. 접속 후 `whoami`가 `ec2-user`를 반환한 줄과 `lsblk`에 나온 8GB 디스크 번호를 확인합니다. 콘솔 로그인 사용자와 서버 내부 사용자가 구별됩니다.

**관련 소스코드**

- [키 보관·접속 조건·명령 결과 · `docs/run-log.md` 14~24줄](https://github.com/damagez7788-cyber/codyssey-main-mission-3-1/blob/main/docs/run-log.md?plain=1#L14-L24)
- [서버와 부팅 디스크 대조 · `docs/cleanup-checklist.md` 7~10줄](https://github.com/damagez7788-cyber/codyssey-main-mission-3-1/blob/main/docs/cleanup-checklist.md?plain=1#L7-L10)

### 3. 웹 서버를 설치하고 응답 확인하기

서버가 켜져 있어도 웹 요청에 답할 프로그램이 준비되어야 합니다. Amazon Linux 2023에 Nginx를 설치하고 즉시 실행한 뒤, 상태 확인 주소인 `/health`에서 `healthy`라는 짧은 답을 돌려주도록 했습니다.

**구현 내용 및 확인 방법**

초기 설정이 끝났다는 `done`, Nginx가 실행 중이라는 `active`를 먼저 확인합니다. 서버 안에서 자기 자신을 가리키는 `127.0.0.1`로 요청했을 때 상태 코드 200과 본문 `healthy`가 함께 보입니다. 외부 PC의 접속 가능 여부는 별도 검사 대상입니다.

**관련 소스코드**

- [설치 명령과 내부 응답 · `docs/run-log.md` 18~34줄](https://github.com/damagez7788-cyber/codyssey-main-mission-3-1/blob/main/docs/run-log.md?plain=1#L18-L34)
- [HTTP 200의 확인 범위 · `docs/run-log.md` 50~55줄](https://github.com/damagez7788-cyber/codyssey-main-mission-3-1/blob/main/docs/run-log.md?plain=1#L50-L55)

### 4. 서버에서 AI에 질문하고 인증키 다루기

**API**는 프로그램이 다른 서비스에 요청을 보내고 답을 받는 통로입니다. API 키는 요청자의 권한을 확인하는 비밀값입니다. 서버의 Python 프로그램이 실행 중에만 `AI_API_KEY` 환경변수를 읽어 요청에 사용하도록 했습니다. 키 값을 코드와 실행 예시에 적지 않고 응답 기록에서도 가립니다.

**구현 내용 및 확인 방법**

서버가 보낸 질문과 Gemini가 반환한 한국어 문장을 나란히 읽습니다. `HTTP_STATUS=200`은 요청이 처리됐다는 뜻이고, 실제 답변 내용은 그 아래 본문에서 확인합니다. 웹 서버의 `healthy`와는 각각 다른 요청의 결과입니다.

**관련 소스코드**

- [키 읽기와 응답 기록 · `call_ai.py` 40~66줄](https://github.com/damagez7788-cyber/codyssey-main-mission-3-1/blob/main/call_ai.py#L40-L66)
- [실제 질문과 답변 · `docs/run-log.md` 36~48줄](https://github.com/damagez7788-cyber/codyssey-main-mission-3-1/blob/main/docs/run-log.md?plain=1#L36-L48)

### 5. 자원별 비용 발생 기준과 삭제 후 재확인

서버를 만들면 부팅 디스크와 공인 주소도 연결될 수 있습니다. EC2는 실행 상태가 되면 컴퓨팅 사용 시간이, EBS는 저장공간이 할당되면 보유 기간과 용량이, 공인 IPv4는 주소가 할당된 동안 사용 시간이 비용 기준이 됩니다. 서버를 멈춰도 남은 디스크는 계속 비용이 발생할 수 있습니다.

**구현 내용 및 확인 방법**

생성한 자원 번호를 적고 스택 삭제 후 서버 종료, 볼륨 목록, 공인 주소 해제, 네트워크와 키페어, 임시 저장 파일과 IAM 사용자를 차례로 대조했습니다. 서울 리전 월간 청구량에는 다른 실습도 포함됩니다. 생성 요청 시각만으로 개별 자원의 청구 시작 시각을 확정할 수 없어 청구 내역과 따로 표시했습니다.

**관련 소스코드**

- [자원별 생성·삭제 대조 · `docs/cleanup-checklist.md` 3~15줄](https://github.com/damagez7788-cyber/codyssey-main-mission-3-1/blob/main/docs/cleanup-checklist.md?plain=1#L3-L15)
- [실제 청구량과 조회 한계 · `docs/cleanup-checklist.md` 37~55줄](https://github.com/damagez7788-cyber/codyssey-main-mission-3-1/blob/main/docs/cleanup-checklist.md?plain=1#L37-L55)
- [최종 누락 확인 · `docs/cleanup-checklist.md` 57~61줄](https://github.com/damagez7788-cyber/codyssey-main-mission-3-1/blob/main/docs/cleanup-checklist.md?plain=1#L57-L61)

### 6. 오류 메시지에서 원인을 좁히고 조치 기록하기

오류가 나면 어느 단계에서 어떤 요청을 보냈는지 먼저 적습니다. 다음으로 오류 문구와 추정 원인을 구분하고, 바꾼 조건과 재시도 결과를 한 쌍으로 남깁니다. 그래야 나중에 같은 증상이 나타날 때 무엇부터 확인할지 알 수 있습니다.

**구현 내용 및 확인 방법**

Gemini가 인증을 거절한 401 기록과 키를 다시 입력한 뒤 받은 200 응답을 비교합니다. 재입력 뒤 성공했다는 사실까지만 확인했습니다. Bedrock의 호출 제한과 Gemini 인증 오류도 별개로 기록했습니다.

**관련 소스코드**

- [오류별 조건과 조치 · `troubleshooting.md` 29~35줄](https://github.com/damagez7788-cyber/codyssey-main-mission-3-1/blob/main/troubleshooting.md?plain=1#L29-L35)
- [인증키가 없을 때의 처리 · `call_ai.py` 47~49줄](https://github.com/damagez7788-cyber/codyssey-main-mission-3-1/blob/main/call_ai.py#L47-L49)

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
