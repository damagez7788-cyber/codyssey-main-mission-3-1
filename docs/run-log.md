# 클라우드 인스턴스 및 AI API 실행 기록

강준권 · 서울 `ap-northeast-2` · 본문은 한국 시간, 명령 출력의 UTC와 GMT는 원문 그대로입니다.

## 12월 18일 접속 증빙

**AWS 콘솔에서 누가 로그인했는지**와 **SSH로 어느 서버에 접속했는지**를 구분했습니다. 서울 리전에서 자원 생성은 프로젝트 역할이 담당했고, 콘솔 로그인은 아래 IAM 사용자로 확인했습니다.

| 확인 항목 | 2026-12-18 서울 실습 기록 |
| --- | --- |
| AWS 접속 계정과 IAM 사용자 ARN | `New Project (********8103)` · `arn:aws:iam::********8103:user/codyssey-mission31-audit` |
| 로그인 근거 | [IAM 콘솔과 CloudTrail](#콘솔-접속-주체와-실습-권한)에서 같은 사용자 이름 확인 |
| 키페어와 PC의 개인키 경로 | `codyssey-mission31-audit-seoul` · `mission3-1-local-verification/audit-seoul-ssh` (실습 후 [삭제 확인](#임시-개인키-경로-재확인)) |
| SSH 접속 대상 | `i-09bceb320ba80fb86` · 서울 `ap-northeast-2a` · Linux 계정 `ec2-user` |

[SSH 성공 출력 원문](#ssh와-내부-nginx-확인) 중 사용자와 부팅 디스크를 확인한 부분입니다.

```text
$ whoami; python3 --version; lsblk -ndo NAME,SERIAL,SIZE
ec2-user
Python 3.9.25
nvme0n1 vol0cd112415198aa5e3   8G
```

`ec2-user`는 서버 안에서 명령을 실행한 계정입니다. 디스크 일련번호에 하이픈을 복원하면 [청구 원장](cur-usage.md)의 `vol-0cd112415198aa5e3`와 일치합니다. IAM 사용자 신원은 콘솔에서 확인했고 [CloudShell 명령 출력](#서울-cloudshell-재확인)은 확보하지 못했습니다.

[12월 18일 IAM 로그인과 SSH](#2026-12-18-전용-iam-사용자와-동일-ec2-재검증) · [실제 AI 요청과 응답](#같은-ec2의-gemini-요청과-응답) · [12월 19일 검사](#서버에서-실행한-검사) · [초기 실습](#이전-실습-기록)

## 2026-12-19 서울 서버 검증

**Python 3.11.18에서 테스트 6개 통과, Nginx 내부 요청 HTTP 200.** 이번에는 API 키를 입력하지 않았습니다. 테스트의 외부 API 응답은 모의 응답입니다. 실제 Gemini 호출은 [12월 18일의 요청과 응답](#같은-ec2의-gemini-요청과-응답)에서 확인합니다.

### 서버와 SSH 접속 준비

- 서울 `ap-northeast-2d` · Amazon Linux 2023 · `t3.micro` · `i-095d03decee1c5467`. 15:29:23 시작 요청, 15:29:35 생성 완료. [CloudTrail 시각 및 종료 기록](cleanup-checklist.md#생성과-종료-요청-기록)과 대조했습니다.
- 키페어 `codyssey-m31-py311-dec19`는 15:28:55 등록 완료. PC의 전용 폴더 `review-20261219/private/lab31`에 개인키를 보관하고 공개키만 등록했습니다. 접속 전 Windows `Get-Acl`에서 허용 규칙 1개와 상속 차단을 확인했습니다. 실습 후 키 파일을 삭제했습니다.
- 보안 그룹 `sg-03082eb1bc16ac724`의 CloudTrail 기록에서 TCP 시작·끝 포트 22와 접속 PC 한 곳(`/32`)을 확인했습니다. 접속 명령의 주소는 가렸습니다.
- 서울 CloudShell은 계정 확인 대기 메시지로 환경을 열지 못했습니다. 이 회차에는 사용자를 추가하지 않았습니다. 이전 IAM 로그인 증빙은 [12월 18일 콘솔 기록](#콘솔-접속-주체와-실습-권한)에 있습니다.

**SSH 접근 확인**　12월 19일 15:29:15 KST의 `AuthorizeSecurityGroupIngress` 기록에서 확인한 필드를 발췌했습니다. 접속 PC의 주소를 가리고 범위만 남겼습니다. `/32`는 IPv4 한 곳만 허용한다는 뜻입니다.

```text
"groupId" :  "sg-03082eb1bc16ac724"
"ipProtocol" :  "tcp"
"fromPort" :  22
"toPort" :  22
"cidrIp" :  "[REDACTED]/32"
```

키 파일의 Windows 접근 권한은 접속 전에 확인한 결과를 요약했습니다. 당시 권한 명령의 전체 출력은 보관하지 못했습니다. 개인키를 잃으면 서버의 공개키와 짝을 이루는 인증을 할 수 없어 해당 키로 SSH 로그인이 실패합니다. [AWS 키페어 설명](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-key-pairs.html)

**운영체제와 웹 서버**　Amazon Linux 2023에서 별도 앱 없이 상태 페이지를 열기 위해 Nginx를 선택했습니다. 초기화 때 `dnf install -y python3.11 nginx`로 설치하고 아래 명령으로 상태 페이지를 만들고 서비스를 켰습니다.

```bash
dnf install -y python3.11 nginx
printf 'healthy\n' > /usr/share/nginx/html/health
systemctl enable --now nginx
```

### 서버에서 실행한 검사

PC에서 `ssh -i ./lab31 ec2-user@<서버주소>` 방식으로 접속했습니다. 아래는 원격 실행 명령 중 결과를 출력한 부분입니다. 테스트 전에는 제출 파일 [call_ai.py](../call_ai.py)와 [test_call_ai.py](../tests/test_call_ai.py)를 서버의 같은 임시 폴더에 두었습니다.

```bash
whoami
date -u '+%Y-%m-%d %H:%M:%S UTC'
lsblk -ndo NAME,SERIAL,SIZE
cloud-init status
systemctl is-active nginx
python3.11 --version
curl -siS --max-time 5 http://127.0.0.1/health
sha256sum call_ai.py test_call_ai.py
python3.11 -B -m unittest -v
```

실제 SSH 출력입니다. 아래 06:32:25 UTC는 한국 시간 15:32:25입니다.

```text
ec2-user
2026-12-19 06:32:25 UTC
nvme0n1 vol014161ece19a4a6cf   8G
status: done
active
Python 3.11.18
HTTP/1.1 200 OK
Server: nginx/1.30.8
Date: Sat, 19 Dec 2026 06:32:28 GMT
Content-Type: application/octet-stream
Content-Length: 8
Last-Modified: Sat, 19 Dec 2026 06:31:32 GMT
Connection: keep-alive
ETag: "6b2624c4-8"
Accept-Ranges: bytes

healthy
e28cefbd349f4071660c3193db23160e7deda9bf79ddd39db586186b9d952cbe  call_ai.py
22ca5b32cb5abdffca5c97eab9cea638a5dde5c18e2457ffc48624adc96cafb3  test_call_ai.py
test_existing_file (test_call_ai.TestClient.test_existing_file) ... ok
test_http_failure (test_call_ai.TestClient.test_http_failure) ... ok
test_missing_key (test_call_ai.TestClient.test_missing_key) ... ok
test_oversized_response_does_not_leave_partial_record (test_call_ai.TestClient.test_oversized_response_does_not_leave_partial_record) ... ok
test_preserves_json_and_redacts_key (test_call_ai.TestClient.test_preserves_json_and_redacts_key) ... ok
test_python_39_stops_before_request (test_call_ai.TestClient.test_python_39_stops_before_request) ... ok

----------------------------------------------------------------------
Ran 6 tests in 0.080s

OK
```

디스크 일련번호에 하이픈을 넣으면 `vol-014161ece19a4a6cf`가 됩니다. [체크리스트](cleanup-checklist.md#자원별-체크리스트)의 디스크와 일치합니다. 저장소에서 같은 검사를 실행하려면 최상위 폴더에서 `python3.11 -B -m unittest discover -s tests -v`를 사용합니다.

## 2026-12-18 전용 IAM 사용자와 동일 EC2 재검증

02:26 KST에 전용 IAM 사용자 접속을 확인했습니다. 02:39 KST에 같은 서울 EC2에서 SSH 접속, 내부 Nginx, 실제 Gemini 응답을 확인했습니다.

### 콘솔 접속 주체와 실습 권한

- **전환 전** · AWS 세션 선택 화면의 계정은 `New Project (********8103)`, 로그인 주체는 Builder ID 프로젝트의 `AccountFullAccessRole`이었습니다.
- **전환 후** · 같은 계정 번호 끝자리 `8103`의 별도 AWS 콘솔 세션에는 `Account access: codyssey-mission31-audit`가 표시됐습니다. 이 IAM 사용자로 로그인하고 서울 리전 `ap-northeast-2`를 선택했습니다. 콘솔 접속에 실제로 쓰인 사용자와 실습 자원 생성에 쓰인 프로젝트 역할을 따로 확인하기 위해 전환했습니다.
- IAM 사용자 목록에 표시된 ARN은 `arn:aws:iam::********8103:user/codyssey-mission31-audit`입니다. IAM의 콘솔 마지막 로그인 표시와 CloudTrail 사용자 이름을 대조했습니다. 서울 CloudTrail에는 이 사용자의 `DescribeRegions`(02:26:46 KST)과 `CreateEnvironment`(02:26:54 KST)이 기록됐습니다.
- 연결 정책은 `AmazonEC2ReadOnlyAccess`, `AWSCloudShellFullAccess`, `AWSCloudTrail_ReadOnlyAccess`입니다. 서버와 네트워크의 생성·삭제는 프로젝트 역할이 시작한 CloudFormation 스택에서 수행했습니다. CloudShell은 계정 확인 대기 오류로 열리지 않아 `aws sts get-caller-identity`의 직접 출력은 확보하지 못했습니다. 위 ARN은 AWS IAM 콘솔에서 읽은 값입니다.

#### 실습 사용자가 CloudShell을 요청한 기록

서울 CloudTrail에서 사용자 이름으로 조회한 이벤트 9건 중 환경 생성 요청을 열었습니다. 2026년 12월 18일 02:26:54 KST에 요청한 사람의 ARN이 위 IAM 콘솔과 일치합니다. 다음은 [CloudTrail 사용자 정보](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-event-reference-user-identity.html)와 요청 필드를 발췌한 것입니다. 계정 번호 일부를 가렸습니다.

```json
{
  "userIdentity": {
    "type": "IAMUser",
    "arn": "arn:aws:iam::********8103:user/codyssey-mission31-audit",
    "userName": "codyssey-mission31-audit"
  },
  "eventTime": "2026-12-17T17:26:54Z",
  "eventSource": "cloudshell.amazonaws.com",
  "eventName": "CreateEnvironment",
  "awsRegion": "ap-northeast-2",
  "sessionCredentialFromConsole": "true"
}
```

이 기록은 콘솔에서 요청한 사용자를 확인하는 근거입니다. 같은 조회 결과에 `GetCallerIdentity` 호출은 없었습니다. CloudShell 터미널에서 명령이 실행됐는지는 이 기록만으로 확인할 수 없습니다.

### SSH와 내부 Nginx 확인

키페어 `codyssey-mission31-audit-seoul`은 02:37:28 KST에 등록이 완료됐습니다. Windows 실습 폴더 `mission3-1-local-verification/audit-seoul-ssh`에 임시 보관했습니다. 접속 전에 Windows ACL에서 허용 주체가 현재 계정 1개뿐이며 상속 규칙이 꺼진 상태(True)를 확인했습니다. 보안 그룹 `sg-05121b70e45bd85bf`은 TCP 22를 검증 PC의 공인 IPv4 한 개(`/32`)에 허용했습니다. 접속 주소와 키 값은 가렸습니다.

EC2 `i-09bceb320ba80fb86`는 02:37:57 시작 요청, 02:38:09 생성 완료된 서울 `ap-northeast-2a`의 `t3.micro`, Amazon Linux 2023입니다. 부팅 설정에 `dnf -y install nginx`와 `systemctl enable --now nginx`를 넣고 상태 확인 경로에 `healthy`를 기록했습니다. SSH에서 실행한 명령과 출력입니다.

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
Content-Type: application/octet-stream
Content-Length: 8
Last-Modified: Thu, 17 Dec 2026 17:39:28 GMT
Connection: keep-alive
ETag: "6b241e50-8"
Accept-Ranges: bytes

healthy
```

### 같은 EC2의 Gemini 요청과 응답

02:39:43 KST, IMDSv2에서 리전 `ap-northeast-2`와 인스턴스 `i-09bceb320ba80fb86`를 재확인한 뒤 실행했습니다. 키는 마스킹된 입력창에서 SSH 표준 입력을 거쳐 EC2의 호출 프로세스 환경변수 `AI_API_KEY`에만 전달했습니다.

당시 실행 도구가 표준 입력에서 키를 읽고 자식 프로세스에만 전달한 코드입니다. 이 회차는 버전 검사를 추가하기 전의 Python 3.9.25에서 수행했습니다.

```python
    env = dict(os.environ, AI_API_KEY=sys.stdin.readline().strip())
    result = subprocess.run(
        [sys.executable, str(program), '--provider', 'gemini', '--model', sys.argv[2], '--out', str(response)],
        env=env, stdout=subprocess.DEVNULL,
    )
```

요청을 재구성한 예시입니다. 키 값과 임시 폴더는 공개하지 않습니다.

```text
python3 call_ai.py --provider gemini --model gemini-3.1-flash-lite --out <임시경로>/response.txt
POST /v1beta/models/gemini-3.1-flash-lite:generateContent
x-goog-api-key: [REDACTED]
{"contents":[{"parts":[{"text":"Reply with one short Korean sentence explaining what a web server does."}]}]}
```

다음은 원격 호출 시 저장한 위치 파일과 응답 파일입니다. 앞의 2줄은 인스턴스 메타데이터에서 읽었습니다. 상태 줄 다음 JSON은 원래 필드와 순서를 유지하되 서명과 요청 식별자 두 값만 가렸습니다. 00:56 회차의 발췌 파일과 구분합니다.

```text
REGION=ap-northeast-2
INSTANCE=i-09bceb320ba80fb86
HTTP_STATUS=200
{
  "candidates": [
    {
      "content": {
        "parts": [
          {
            "text": "웹 서버는 웹 브라우저의 요청을 받아 웹 페이지를 전달해 주는 역할을 합니다.",
            "thoughtSignature": "[REDACTED]"
          }
        ],
        "role": "model"
      },
      "finishReason": "STOP",
      "index": 0
    }
  ],
  "usageMetadata": {
    "promptTokenCount": 13,
    "candidatesTokenCount": 20,
    "totalTokenCount": 33,
    "promptTokensDetails": [
      {
        "modality": "TEXT",
        "tokenCount": 13
      }
    ],
    "serviceTier": "standard"
  },
  "modelVersion": "gemini-3.1-flash-lite",
  "responseId": "[REDACTED]"
}
```

입력 13토큰과 답변 20토큰이 합계 33토큰으로 기록됐습니다. `STOP`은 모델의 생성 종료 사유입니다. HTTP 상태와 실제 답변은 서로 따로 확인했습니다.

### 키가 남을 수 있는 곳과 확인 범위

- **명령과 화면**　키 문자열을 명령행에 적으면 셸 기록에 남을 수 있습니다. 가린 입력창에서 받아 SSH 표준 입력으로 전송해 키를 명령의 인자로 쓰지 않았습니다.
- **프로세스와 파일**　환경변수는 자식 프로세스에 전달되므로 호출용 프로세스로 범위를 좁혔습니다. 서버의 `TemporaryDirectory`에서만 실행 파일과 응답을 만들었습니다. 키를 담은 `.env` 파일은 사용하지 않았습니다. 종료된 서버의 전체 셸 기록을 사후 검사한 자료는 없습니다.
- **제출본**　공개 전 파일 목록과 본문에서 실제 키, 개인키, 비밀번호, 인증 헤더 값과 접속 PC 주소를 점검했습니다. 응답의 서명과 요청 ID도 가렸습니다. 키가 공개되면 즉시 폐기하고 재발급한 뒤 사용 내역을 확인합니다.

### HTTP 200의 확인 범위

| 요청 | 확인된 범위 | 별도 확인이 필요한 항목 |
| --- | --- | --- |
| 12월 17일 첫 EC2의 외부 HTTPS 요청 | 서버가 외부로 보낸 요청에 200을 받음 | 외부 PC에서 이 서버로 접속할 수 있는지, 모델 호출이 허용되는지 |
| 12월 18일 EC2 내부 Nginx `GET http://127.0.0.1/health` | 같은 EC2의 Nginx가 요청을 받아 `healthy`를 응답함 | 인터넷의 다른 PC에서 이 서비스에 접속할 수 있는지 |
| 같은 EC2에서 Gemini `POST …:generateContent` | Gemini API 인증과 모델 요청이 성공했으며 실제 답변을 받음 | Bedrock 호출 권한, AWS IAM 로그인 주체 및 CloudShell STS 명령 성공 |

[같은 인스턴스의 종료 및 IAM 정리 기록](cleanup-checklist.md#전용-사용자-재검증-정리와-과금-확인)

### 실행 환경과 신원 재확인

**당시 결과** · 12월 18일 서버에서 확인한 Python은 3.9.25입니다. CloudShell은 “환경을 생성할 수 없습니다. 계정 확인이 진행 중입니다.”라는 메시지를 표시했습니다. 로그인한 IAM 사용자 ARN은 콘솔에서 확인했고 CloudShell의 STS 출력은 확보하지 못했습니다. EC2 내부 사용자인 `ec2-user`와 AWS 계정에 로그인한 IAM 사용자는 역할이 다릅니다.

**다시 확인할 때 사용할 명령** · 아래는 절차 설명입니다. 이전에 얻은 출력과 구별합니다.

1. 실습용 IAM 사용자로 로그인합니다. 서울 리전의 **CloudShell**에서 아래 명령을 실행해 현재 자격 증명의 계정 번호와 ARN을 콘솔의 사용자와 비교합니다. 계정 번호와 고유 ID는 공개본에서 가립니다. 프로젝트 역할이나 EC2 역할로 실행하면 다른 주체가 나옵니다.

```bash
aws sts get-caller-identity --region ap-northeast-2 --output json
```

2. **SSH로 접속한 Amazon Linux 2023 서버**에서 시스템 Python을 유지하고 3.11을 별도로 사용합니다. 웹 서버 설치와 로컬 상태 확인은 아래 순서입니다.

```bash
sudo dnf install -y python3.11 nginx
python3.11 --version
sudo systemctl enable --now nginx
printf 'healthy\n' | sudo tee /usr/share/nginx/html/health
curl -i --max-time 6 http://127.0.0.1/health
```

3. **서버의 Bash**에서 아래 예시처럼 키를 가려서 입력합니다. 괄호 안에서만 환경변수가 유지됩니다. 터미널 기록에 키 값을 직접 쓰지 않습니다. 사용 중인 키는 자식 프로세스에서도 읽을 수 있으므로 실행 범위를 제한합니다. 출력 파일은 이번에 만든 전용 디렉터리에만 보관하고, 공개할 때는 키·서명·응답 ID를 검토합니다.

```bash
(
  set -eu
  set +x
  umask 077
  output_dir=$(mktemp -d)
  trap 'unset AI_API_KEY' EXIT
  read -rs -p 'API 키 입력 ' AI_API_KEY
  printf '\n'
  export AI_API_KEY
  python3.11 call_ai.py --provider gemini --model gemini-3.1-flash-lite --out "$output_dir/response.txt"
)
```

4. 상태와 JSON 본문을 확인하고, 제출용으로 가린 사본과 원본을 구분합니다. 작업 뒤 환경변수와 셸 기록, 임시 파일, SSH 키 보관 위치를 확인합니다. 실제 12월 18일에는 SSH 표준 입력을 사용했고 원격 임시 폴더 안에서만 응답 파일을 만들었습니다. 12월 19일 작업 PC의 기존 `audit-seoul-ssh` 경로에 개인키 파일이 남아 있지 않음을 확인했습니다.

[AWS의 Python 버전 안내](https://docs.aws.amazon.com/linux/al2023/ug/python.html) · [STS 명령과 반환값](https://docs.aws.amazon.com/cli/latest/reference/sts/get-caller-identity.html)

## 이전 실습 기록

### 12월 17일 연결 검사

- `i-0234c0225a2fa1970` · 서울 `ap-northeast-2b`의 Amazon Linux 2023, t3.micro, 부팅 디스크 `vol-05d64e9028c09d692`. EC2에서 STS로 확인한 대상은 Bedrock을 호출할 때 사용한 서버 역할입니다. 내부 Nginx와 외부 HTTPS는 200을 반환했지만 Bedrock 호출은 두 번 거부됐습니다.
- PC의 첫 Gemini 요청은 401이었습니다. 같은 모델에 키를 다시 입력하고 21:47:57 KST에 HTTP 200을 받았습니다.
- `i-031a727286c99a231` · 서울 `ap-northeast-2a`, 부팅 디스크 `vol-058c15d6208d88b6c`. 스택 생성 완료 시각은 21:54:41 KST입니다. 연결 시험값으로 보낸 Gemini 요청은 HTTP 400이었습니다. 네트워크로 API까지 닿았지만 인증된 AI 답변은 얻지 못한 회차입니다.

### 서울 EC2 실제 Gemini 응답

12월 18일 00:56:42 KST · `i-0cc498d3ed15eb4f3` · 서울 `ap-northeast-2b` · Amazon Linux 2023 · t3.micro. 프로젝트 역할에서 만든 스택은 00:47:36에 준비됐습니다. 키페어는 `codyssey-3-1-final-seoul`, 개인키 위치는 `mission3-1-local-verification/final-seoul-ssh`였습니다. SSH는 접속 PC 한 곳에만 허용했고 개인키는 이후 삭제했습니다.

```text
$ whoami && python3 --version && lsblk -ndo NAME,SERIAL,SIZE
ec2-user
Python 3.9.25
nvme0n1 vol00278e6ebff528ab8   8G
```

`gemini-3.1-flash-lite`에서 HTTP 200과 종료 사유 `STOP`을 확인했습니다. 답변은 “웹 서버는 클라이언트의 요청을 받아 웹 페이지나 데이터를 전달하는 역할을 합니다.”였습니다. [이 회차의 응답 발췌](gemini-response-excerpt.txt) · [초기 자원 정리](cleanup-checklist.md#이전-실습의-자원-정리)

## 서울 CloudShell 재확인

**2026-12-29 KST** · 실습 계정 `New Project (********8103)`의 프로젝트 역할로 서울 리전을 다시 열었습니다. AWS가 “환경을 생성할 수 없습니다. 계정 확인이 진행 중입니다.”라고 표시해 `aws sts get-caller-identity`를 실행하지 못했습니다. 이 결과는 18일 전용 IAM 사용자로 실행한 출력이 아닙니다. 기존 환경은 삭제하지 않았습니다.

**2026-12-19 16:25 KST** · 서울 리전에서 프로젝트 역할로 CloudShell을 열었습니다. 명령 입력창이 준비되기 전에 계정 확인 안내가 나타났습니다. [화면 문구와 재확인 방법](troubleshooting.md#cloudshell-계정-확인-단계)

CloudTrail 이벤트 기록에서 확인한 필드만 발췌했습니다. 원본 시각은 UTC이며 한국 시간으로 16:25:35입니다.

```json
{
  "userIdentity": { "type": "AssumedRole" },
  "eventTime": "2026-12-19T07:25:35Z",
  "eventSource": "cloudshell.amazonaws.com",
  "eventName": "CreateEnvironment",
  "awsRegion": "ap-northeast-2"
}
```

- **확인한 사실** — 프로젝트 역할로 서울에 환경 생성을 요청했습니다. CloudTrail의 오류 코드 표시는 `-`였습니다. 이 기록만으로 터미널 준비 여부는 알 수 없습니다.
- **실행하지 못한 명령** — `aws sts get-caller-identity`. 입력창이 없어 명령을 실행하지 못했고 출력도 없습니다.
- **사용자 구분** — [12월 18일 콘솔 로그인](#콘솔-접속-주체와-실습-권한)은 실습용 IAM 사용자로 진행했습니다. 그 사용자는 실습 후 삭제했습니다. 19일의 프로젝트 역할로 조회하면 해당 역할의 신원만 확인할 수 있습니다.

## 임시 개인키 경로 재확인

2026-12-19 16:28:46 KST에 작업 PC에서 아래 PowerShell 명령을 실행했습니다. 기준 폴더는 `mission3-1-publish/review-20261219`입니다. 키 내용은 읽지 않았습니다.

```powershell
$keys = 'private/lab31', '../../mission3-1-local-verification/audit-seoul-ssh', '../../mission3-1-local-verification/final-seoul-ssh'
foreach ($key in $keys) {
    [pscustomobject]@{ Name = Split-Path -Leaf $key; Folder = Test-Path -LiteralPath (Split-Path -Parent $key) -PathType Container; Exists = Test-Path -LiteralPath $key }
}
```

```text
Name            Folder Exists
----            ------ ------
lab31             True  False
audit-seoul-ssh   True  False
final-seoul-ssh   True  False
```

세 상위 폴더 모두 존재했고 지정한 세 경로에는 파일이 남아 있지 않았습니다. 이 검사는 기록한 경로에 한정됩니다. [AWS 키페어와 볼륨 정리 결과](cleanup-checklist.md#자원별-체크리스트)는 콘솔에서 별도로 확인했습니다.
