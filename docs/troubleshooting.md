# 실습 오류 및 조치 기록

강준권 · 본과정 3-1 · 서울 `ap-northeast-2` · 2026년 12월 17~19일

## 문제가 생긴 지점과 확인 결과

| 발생 조건 | 관찰한 메시지 또는 상태 | 원인을 좁힌 단서 | 수행한 조치 | 확인 결과 |
| --- | --- | --- | --- | --- |
| 12월 18일 전용 IAM 사용자로 서울 CloudShell 실행, 19일 프로젝트에서 다시 확인 | `환경을 생성할 수 없습니다. 계정 확인이 진행 중입니다.` | 명령을 입력하기 전에 환경 생성 단계에서 차단됨 | IAM 콘솔의 ARN과 CloudTrail의 호출 사용자 대조 | [전용 사용자의 콘솔 로그인](run-log.md#콘솔-접속-주체와-실습-권한) 확인. CloudShell의 STS 출력은 아직 없음 |
| 12월 17일 서울 EC2에서 Bedrock Titan Text Embeddings V2를 두 번 호출 | `ValidationException: Operation not allowed` | 외부 HTTPS 통신 성공. 적용 한도는 요청과 토큰 모두 분당 0 | 서울 리전과 모델 한도를 대조하고 Gemini로 전환 | Bedrock 제한은 유지. 18일 EC2에서 Gemini HTTP 200과 본문 확인 |
| PC의 첫 Gemini 인증 | HTTP 401 · `UNAUTHENTICATED` · `ACCESS_TOKEN_TYPE_UNSUPPORTED` | 인증 단계에서 실패. 입력 오류 여부는 확정할 수 없음 | 입력창에서 키를 다시 입력해 같은 요청으로 검증 | PC에서 HTTP 200 확인 후 서울 EC2에서도 실제 답변 확인 |
| 12월 18일 첫 SSH 직후 내부 웹 요청 | `curl: (7) Failed to connect to 127.0.0.1:80` | `cloud-init`은 `running`, Nginx는 `inactive` | 초기화가 끝날 때까지 기다린 뒤 같은 주소로 재요청 | `done`, `active`, [HTTP 200 및 healthy](run-log.md#ssh와-내부-nginx-확인) |
| 12월 19일 서버 부팅 직후 | `python3.11: command not found` | 설치 작업이 진행 중. 기존 서버의 Python은 3.9.25 | `cloud-init status --wait` 후 `python3.11 --version`으로 확인 | Python 3.11.18에서 [테스트 6개 통과](run-log.md#서버에서-실행한-검사). 실제 API 키는 사용하지 않음 |
| Windows에서 여러 줄을 SSH로 전달 | `ambiguous redirect` | 마지막 줄 리디렉션에 줄바꿈 문자가 붙었음 | 끝줄을 분리하고 SSH 종료 상태와 테스트 출력을 함께 확인 | 테스트 출력 끝에 `OK` 확인 |
| 개별 자원의 청구 시간 조회 | 실습 계정의 내보내기 목록 조회 권한 제한 | 기본 보고서에 자원 ID 누락 | 관리 계정에서 12월 CUR 2.0의 자원 ID와 사용 유형 대조 | [12월 29일 확인한 두 실습의 청구 기록](cur-usage.md) |

## 서버 준비 전후의 실제 출력

12월 18일 같은 EC2에서 `whoami`, `python3 --version`, `lsblk -ndo NAME,SERIAL,SIZE`, `cloud-init status`, `systemctl is-active nginx` 순으로 확인한 출력입니다. 위쪽은 준비 중, 아래쪽은 설치 완료 후의 기록입니다.

```text
ec2-user
Python 3.9.25
nvme0n1 vol0cd112415198aa5e3   8G
status: running
inactive
```

```text
ec2-user
Python 3.9.25
nvme0n1 vol0cd112415198aa5e3   8G
status: done
active
HTTP/1.1 200 OK
```

## AWS Bedrock 호출 거부

12월 17일에 Service Quotas에서 확인한 값입니다. 모델의 리전 지원 여부와 실습 계정에서 쓸 수 있는 한도는 별개입니다.

| Amazon Titan Text Embeddings V2 온디맨드 | 계정 적용값 | AWS 기본값 | 조정 가능 여부 |
| --- | ---: | ---: | --- |
| 분당 요청 | 0 | 6,000 | 조정 불가 |
| 분당 토큰 | 0 | 300,000 | 조정 불가 |

적용 한도가 0으로 설정된 이유는 화면에 표시되지 않았습니다. [AWS 오류 안내](https://www.repost.aws/knowledge-center/bedrock-invokemodel-api-error) · [실제 Gemini 응답](run-log.md#같은-ec2의-gemini-요청과-응답)

## CloudShell 계정 확인 단계

2026-12-19 16:25 KST와 12월 29일 실습 프로젝트 역할로 서울 CloudShell을 열었을 때 같은 계정 확인 안내가 나타났습니다. [최근 시도와 확인 범위](run-log.md#서울-cloudshell-재확인)

> 환경을 생성할 수 없습니다. 계정 확인이 진행 중입니다. 새 계정의 경우 최대 2일이 걸릴 수 있습니다.

[CloudTrail 요청 기록](run-log.md#서울-cloudshell-재확인)과 화면을 대조했습니다. 환경 생성 요청 뒤 명령 입력 단계까지 진행되지 않았습니다. 화면에서 계정 확인 완료 시각은 알 수 없었습니다.

다음 확인 때는 터미널에 명령을 입력할 수 있는지 먼저 봅니다. 입력할 수 있으면 [신원 조회 명령](run-log.md#실행-환경과-신원-재확인)을 실행하고 콘솔의 로그인 주체와 출력의 `Arn`을 비교합니다. `assumed-role/`이 보이면 역할 세션으로 구분합니다. 실습용 IAM 사용자를 확인하려면 해당 사용자 세션에서 나온 `user/` 뒤의 이름까지 일치해야 합니다. 공개 기록에서는 계정 번호와 고유 ID를 가립니다.
