# 실습 오류 및 조치 기록

| 실제 오류 | 확인한 원인 또는 단서 | 조치와 결과 |
| --- | --- | --- |
| AWS CloudShell 환경 생성 시 계정 확인 진행 중 | 서울 CloudShell 세션을 열지 못했습니다 | 서울 CloudFormation과 SSH로 실습 EC2 구성 및 접속 확인 |
| AWS Bedrock `ValidationException: Operation not allowed` | 서울 Titan Text Embeddings V2의 계정 적용 한도가 분당 요청 0건, 분당 토큰 0개였습니다 | Gemini 호출 옵션을 사용해 서울 EC2에서 HTTP 200과 실제 답변 확인 |
| Gemini HTTP 401 `ACCESS_TOKEN_TYPE_UNSUPPORTED` | 첫 PC 검증에서 발생. 오류만으로 키 거부의 세부 사유는 확정할 수 없습니다 | 같은 무료 프로젝트 키를 다시 입력해 PC HTTP 200 확인. 이후 서울 EC2에서도 인증하고 HTTP 200 확인 |

[기존 오류 상세](../troubleshooting.md) · [최종 응답](../seoul-gemini-verified.md)


## 2026-12-18 재검증 중 오류와 실제 조치

| 현상 | 발생 조건과 실제 메시지 | 조치 및 결과 |
| --- | --- | --- |
| IAM 사용자 CloudShell 시작 차단 | 서울 콘솔에 `codyssey-mission31-audit`로 로그인. “환경을 생성할 수 없습니다. 계정 확인이 진행 중입니다.” | IAM 콘솔 ARN 표시와 서울 CloudTrail의 해당 사용자 호출을 확인했습니다. CloudShell의 STS 명령 출력은 확보하지 못했습니다. |
| 서버 내부 HTTP 접속 거부 | 첫 SSH 직후 `curl: (7) Failed to connect to 127.0.0.1:80`, `cloud-init status: running`, Nginx `inactive` | 설치를 기다린 뒤 `status: done`, `active`, `HTTP/1.1 200 OK` 및 `healthy`를 같은 EC2에서 확인했습니다. |
| 자원별 청구 사용 시작 시각 미확보 | 청구서에는 해당 월의 합계가 있었고 기존 비용 내보내기는 0건 | 자원별 과금 조건, CloudTrail 생성·종료 시각, 청구 합계 확인을 구분해 문서화했습니다. |

같은 인스턴스에서 Gemini 요청도 HTTP 200과 한국어 본문으로 끝났습니다. [실행 출력](run-log.md#2026-12-18-전용-iam-사용자와-동일-ec2-재검증) · [정리와 청구 조회](cleanup-checklist.md#전용-사용자-재검증-정리와-과금-확인)

## 실행 환경과 기록 보완

- **CloudShell** · 계정 확인 단계에서 환경 생성이 막혀 STS 명령의 출력이 없습니다. IAM 콘솔과 CloudTrail로 확인한 로그인 주체를 실행 기록에 구분했습니다. 계정 확인이 끝난 뒤 같은 실습 사용자로 로그인한 세션에서만 명령 결과를 비교할 수 있습니다.
- **Python** · 기존 서버의 `python3 --version` 결과는 `Python 3.9.25`입니다. Amazon Linux 2023의 시스템 Python은 그대로 두고 실습에는 `python3.11`을 지정하도록 절차를 고쳤습니다. 3.10 미만 실행을 막는 검사도 추가했습니다.
- **응답 확인** · 요약만으로는 모델과 사용량을 확인하기 어려웠습니다. 저장해 둔 서버 응답에서 상태 줄과 JSON을 복원해 [실제 요청과 응답](run-log.md#같은-ec2의-gemini-요청과-응답)에 함께 적었습니다.
- **과금 확인** · [자원별 표](cleanup-checklist.md)에 생성 완료, 과금 조건, 정리 결과를 나눴습니다. 월간 사용량은 서로 다른 실습을 합친 값이므로 개별 시작 시각을 역산하지 않았습니다.

## 2026-12-19 재실습

1. **서울 CloudShell에 계정 확인 대기 안내가 다시 표시됐습니다.** 환경이 열리지 않아 `aws sts get-caller-identity`를 실행할 수 없었습니다. 계정을 추가로 만들지 않았습니다. 서버에 SSH로 접속해서 얻은 사용자 이름은 서버 내부 계정만 증명합니다.
2. **첫 접속 때 `python3.11: command not found`가 나왔습니다.** 초기화 상태가 `running`이고 Nginx는 `inactive`였습니다. `cloud-init status --wait`로 초기화 완료를 기다린 뒤 `Python 3.11.18`, `active`, `healthy`를 확인했습니다.
3. **Windows에서 전송한 명령 끝에 `ambiguous redirect` 오류가 발생했습니다.** 마지막 줄에 남는 줄바꿈 문자가 리디렉션에 붙지 않게 명령과 끝줄을 분리했습니다. SSH의 종료 상태와 [테스트 6건의 실제 출력](run-log.md#서버에서-실행한-검사)을 함께 확인했습니다.
