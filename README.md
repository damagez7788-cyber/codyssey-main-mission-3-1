> **2026-12-18 최종 완료** · 서울 EC2에서 Gemini HTTP 200과 한국어 답변을 확인했고 서버와 디스크 정리도 완료했습니다. [최종 실행 및 정리 증빙](seoul-gemini-verified.md)

# AWS 작업 공간과 실제 AI 연결

강준권 · 본과정 3-1.
2026-12-17 서울 EC2·SSH·Nginx 검증과 정리를 완료했습니다. 서울 Bedrock의 Titan Text Embeddings V2 계정 적용 한도가 분당 요청과 토큰 모두 0임을 확인했습니다. PC에서 Gemini API의 HTTP 200과 답변을 확인했고 서울 EC2에서는 Gemini API까지의 연결을 확인했습니다. 서울 EC2에서 실제 AI 답변을 받는 검증이 남아 있습니다. [실제 실행 기록](run-log.md) · [오류 기록](troubleshooting.md) · [정리 확인](cleanup-checklist.md)

## 과제 목표와 확인 위치

실행과 정리 결과는 실행 기록 및 점검표에서, AI 요청 처리 과정은 호출 코드에서 확인할 수 있습니다.

### 1. 서울 리전에 실습용 작업 공간 마련하기

EC2는 AWS에서 빌려 쓰는 컴퓨터이고 EBS는 그 컴퓨터에 연결하는 디스크입니다. 서울 리전에서 EC2를 만들고 SSH로 접속했습니다. 서버 내부에서 Nginx의 `/health` 응답이 HTTP 200임을 확인했습니다.

**평가자에게 보여줄 곳**

실행 기록에서 계정·리전·SSH·HTTP 결과를 보여줍니다. [실행 기록](run-log.md)

### 2. 클라우드에서 AI API 요청하기

서버에서 Python 프로그램으로 AI API에 요청하고 응답을 기록할 수 있게 준비했습니다. API 키는 실행할 때 환경변수로 전달합니다.

**평가자에게 보여줄 곳**

요청을 만드는 코드와 응답을 기록하는 부분을 보여줍니다. 서울 리전 EC2에서 실제 요청했고 AWS Bedrock의 거부를 기록했습니다. [AI 호출 코드](call_ai.py)

### 3. 실습 자원 정리 확인하기

사용한 서버를 종료하고 부팅 디스크가 삭제됐음을 AWS에서 확인했습니다. 생성과 삭제를 확인한 기록을 남겼습니다.

**평가자에게 보여줄 곳**

정리 점검표에서 확인할 자원과 기록할 항목을 보여줍니다. [정리 점검표](cleanup-checklist.md)

## 실행 전 확정할 것

- 본인 AWS 계정의 루트 MFA, IAM 일반 사용자, 무료/유료 플랜 및 예산 알림 상태를 확인합니다. 루트로 실습하지 않습니다.
- 서울 ap-northeast-2, EC2 t3.micro 1대, EBS 8GiB, 실제 필요한 SG와 키페어만 사용합니다. 무료라고 가정하지 않으며 EC2·EBS·공인 IPv4 비용을 확인하고 사용 기간·한도를 승인받은 뒤 생성합니다.
- 키페어 생성 시 이름·저장 위치·시각을 기록하고 개인키는 소유자만 읽게 보관합니다. 저장소에 올리지 않습니다.
- 다른 서비스가 쓰는 서버·키·권한·네트워크는 변경하지 않습니다. API 호출은 계정 비용이 발생할 수 있습니다.

## 검증 순서

1. AWS CloudShell에서 `aws sts get-caller-identity --region ap-northeast-2`로 IAM 사용자 ARN을 확인해 run-log.md에 실제 결과를 기록합니다. `sts`는 호출자 계정/권한 확인이고 읽기 전용입니다. 외부 공유 시 계정 식별 정보 공개 범위를 확인합니다.
2. 인스턴스를 만들고 내 IP/32에만 SSH를 열어 실제로 접속합니다. 3-2의 새 학습용 VPC 템플릿을 함께 쓸 수 있지만 각 미션의 증거를 구분합니다.
3. 서버 안에서 `whoami`, OS 확인, Nginx 실행과 `curl -i http://127.0.0.1/health`의 실제 HTTP 200을 기록합니다. 200은 서버가 요청을 처리했다는 뜻입니다.
4. EC2에서 셸 명령 추적을 끈 뒤 `read -rs AI_API_KEY`로 키를 화면에 표시하지 않고 입력하고, `export AI_API_KEY`를 실행합니다. OpenAI는 `python3 call_ai.py --model 모델이름 --out ai-response.txt`를 실행합니다. Gemini는 `python3 call_ai.py --provider gemini --model 모델이름 --out ai-response.txt`를 실행합니다. 각 계정에서 활성화된 모델을 지정합니다. 호출 결과에는 HTTP 상태와 응답 본문이 기록됩니다.
5. 응답 확인 후 `unset AI_API_KEY`로 현재 셸 변수를 지웁니다. shell history·스크립트·환경 파일에 키를 직접 적지 않았는지 확인합니다.
6. 생성한 EC2·EBS·키페어·SG·공인 IPv4의 ID와 생성/정리 시각을 체크리스트에 기록합니다. 실제 AWS 정리 후 CloudTrail의 RunInstances·TerminateInstances 이벤트를 확인합니다. 로그 지연이 있으면 재확인 시각도 남깁니다.

## 제출 문서

cleanup-checklist.md, run-log.md, troubleshooting.md에 실제 수행 기록을 정리했습니다. 예시와 실제 결과를 섞지 않습니다. call_ai.py의 HTTP 비정상 응답도 원문으로 기록하지만 인증 헤더·API 키는 출력하지 않습니다. 모든 응답은 외부 공개 전에 개인정보 포함 여부를 검토합니다.

AWS 서버 실습은 검증했습니다. AI 성공 응답을 확인하려면 서울 EC2에서 인증한 API를 호출하고 HTTP 2xx와 실제 답변을 함께 확인합니다.
