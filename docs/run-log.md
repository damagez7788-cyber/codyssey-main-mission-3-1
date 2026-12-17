# 클라우드 인스턴스 및 AI API 실행 기록

## 2026-12-18 전용 IAM 사용자와 동일 EC2 재검증

02:26 KST에 전용 IAM 사용자 접속을 확인했습니다. 02:39 KST에 같은 서울 EC2에서 SSH 접속, 내부 Nginx, 실제 Gemini 응답을 확인했습니다.

### 콘솔 접속 주체와 실습 권한

- **전환 전** · AWS 세션 선택 화면의 계정은 `New Project (********8103)`, 로그인 주체는 Builder ID 프로젝트의 `AccountFullAccessRole`이었습니다.
- **전환 후** · 같은 계정 번호 끝자리 `8103`의 별도 AWS 콘솔 세션에는 `Account access: codyssey-mission31-audit`가 표시됐습니다. 이 IAM 사용자로 로그인하고 서울 리전 `ap-northeast-2`를 선택했습니다. 콘솔 접속에 실제로 쓰인 사용자와 실습 자원 생성에 쓰인 프로젝트 역할을 따로 확인하기 위해 전환했습니다.
- IAM 사용자 목록에 표시된 ARN은 `arn:aws:iam::********8103:user/codyssey-mission31-audit`입니다. IAM의 콘솔 마지막 로그인 표시와 CloudTrail 사용자 이름을 대조했습니다. 서울 CloudTrail에는 이 사용자의 `DescribeRegions`(02:26:46 KST)과 `CreateEnvironment`(02:26:54 KST)이 기록됐습니다.
- 연결 정책은 `AmazonEC2ReadOnlyAccess`, `AWSCloudShellFullAccess`, `AWSCloudTrail_ReadOnlyAccess`입니다. 서버와 네트워크의 생성·삭제는 프로젝트 역할이 시작한 CloudFormation 스택에서 수행했습니다. CloudShell은 계정 확인 대기 오류로 열리지 않아 `aws sts get-caller-identity`의 직접 출력은 확보하지 못했습니다. 위 ARN은 AWS IAM 콘솔에서 읽은 값입니다.

### SSH와 내부 Nginx 확인

키페어는 `codyssey-mission31-audit-seoul`입니다. Windows 실습 폴더 `mission3-1-local-verification/audit-seoul-ssh`에 임시 보관했습니다. 접속 전에 Windows ACL에서 허용 주체가 현재 계정 1개뿐이며 상속 규칙이 꺼진 상태(True)를 확인했습니다. 보안 그룹 `sg-05121b70e45bd85bf`은 TCP 22를 검증 PC의 공인 IPv4 한 개(`/32`)에 허용했습니다. 접속 주소와 키 값은 가렸습니다.

EC2 `i-09bceb320ba80fb86`는 서울 `ap-northeast-2a`의 `t3.micro`, Amazon Linux 2023입니다. 부팅 설정에 `dnf -y install nginx`와 `systemctl enable --now nginx`를 넣고 상태 확인 경로에 `healthy`를 기록했습니다. SSH에서 실행한 명령과 출력입니다.

```text
$ whoami; python3 --version; lsblk -ndo NAME,SERIAL,SIZE
ec2-user
Python 3.9.25
nvme0n1 vol0cd112415198aa5e3   8G
$ cloud-init status; systemctl is-active nginx
status: done
active
$ curl -siS --max-time 6 http://127.0.0.1/health
HTTP/1.1 200 OK
Server: nginx/1.30.8
Date: Thu, 17 Dec 2026 17:39:39 GMT

healthy
```

### 같은 EC2의 Gemini 요청과 응답

02:39:43 KST, IMDSv2에서 리전 `ap-northeast-2`와 인스턴스 `i-09bceb320ba80fb86`를 재확인한 뒤 실행했습니다. 키는 마스킹된 입력창에서 SSH 표준 입력을 거쳐 EC2의 호출 프로세스 환경변수 `AI_API_KEY`에만 전달했습니다.

```text
python3 call_ai.py --provider gemini --model gemini-3.1-flash-lite --out <임시경로>/response.txt
POST /v1beta/models/gemini-3.1-flash-lite:generateContent
요청: Reply with one short Korean sentence explaining what a web server does.
HTTP_STATUS=200
modelVersion=gemini-3.1-flash-lite
finishReason=STOP
웹 서버는 웹 브라우저의 요청을 받아 웹 페이지를 전달해 주는 역할을 합니다.
```

### HTTP 200의 확인 범위

| 요청 | 확인된 범위 | 별도 확인이 필요한 항목 |
| --- | --- | --- |
| EC2 내부 Nginx `GET http://127.0.0.1/health` | 같은 EC2의 Nginx가 요청을 받아 `healthy`를 응답함 | 인터넷의 다른 PC에서 이 서비스에 접속할 수 있는지 |
| 같은 EC2에서 Gemini `POST …:generateContent` | Gemini API 인증과 모델 요청이 성공했으며 실제 답변을 받음 | Bedrock 호출 권한, AWS IAM 로그인 주체 및 CloudShell STS 명령 성공 |

[같은 인스턴스의 종료 및 IAM 정리 기록](cleanup-checklist.md#전용-사용자-재검증-정리와-과금-확인)

## 이전 실습 기록 · 2026-12-18 00:56 KST

2026-12-18 00:56:42 KST, 서울 `ap-northeast-2` EC2 `i-0cc498d3ed15eb4f3`에서 `gemini-3.1-flash-lite` 호출에 성공했습니다. HTTP 200, 종료 사유 STOP, 답변은 “웹 서버는 클라이언트의 요청을 받아 웹 페이지나 데이터를 전달하는 역할을 합니다.”입니다. 키는 SSH 표준 입력을 거쳐 서버에서 `AI_API_KEY` 환경변수로 사용했습니다.

- [00:56 KST 실제 응답 및 정리 기록](../seoul-gemini-verified.md)
- [첫 서울 실습에서 SSH와 내부 HTTP 200을 확인한 기록](../run-log.md)

이 시각의 실습은 Builder ID 프로젝트 역할 세션을 사용했고, 키페어 `codyssey-3-1-final-seoul`과 SSH 22/tcp 단일 IPv4 `/32` 허용을 적용했습니다. 실습 키는 로컬 임시 폴더에 보관 후 삭제했습니다. 전용 IAM 사용자 로그인·ARN과 SSH 키 권한은 이어서 진행한 02:26~02:39 KST 재검증에서 확인했습니다.
