# 서울 실습 자원 점검 및 정리 체크리스트

## 2026-12-19 서울 서버 자원 정리

강준권 · 서울 `ap-northeast-2` · 시각은 모두 한국 시간(KST, UTC+9)

**정리 결과**  서버는 종료됐고 서울 리전의 EBS 볼륨은 0개였습니다. 자동 할당 공인 주소가 사라졌고 스택 자원 10개와 임시 S3 버킷까지 정리했습니다. 새 IAM 사용자는 만들지 않았습니다.

### 자원별 체크리스트

생성 시각은 CloudFormation의 `CREATE_COMPLETE`를 옮겼습니다. 디스크와 공인 주소 등 별도 이벤트가 없는 항목에는 콘솔에서 확인한 범위만 적었습니다. **과금 시작 시점**은 사용료가 발생하기 시작하는 조건입니다. 각 자원의 청구 원장에 찍힌 시작 시각과 실제 크레딧 차감액은 확인되지 않았습니다.

| 자원 | 식별자 | 생성 시각 | 과금 시작 시점 | 정리 후 조회 결과 |
| --- | --- | --- | --- | --- |
| EC2 인스턴스 | `i-095d03decee1c5467` · t3.micro | 15:29:35 | [실행 상태](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-instance-lifecycle.html) 진입부터. 첫 SSH 접속 전에도 요금 발생 | 15:33:26 삭제 완료, EC2 콘솔 **종료됨** |
| 키페어 | `codyssey-m31-py311-dec19` | 15:28:55 | 해당 없음 · 키페어 등록 자체는 무료 | 15:33:28 삭제 완료, PC에서 임시 개인키와 공개키 삭제 확인 |
| EBS 볼륨 | `vol-014161ece19a4a6cf` · 암호화 gp3 8 GiB | 15:29 (콘솔 분 단위) | [저장공간 할당](https://aws.amazon.com/ebs/pricing/)부터 해제까지. 서버만 중지하면 비용이 계속 발생할 수 있음 | 종료 시 삭제, 서울 볼륨 목록 **0개** |
| 보안 그룹 | `sg-03082eb1bc16ac724` · TCP 22, 접속 PC 하나(/32) | 15:29:16 | 해당 없음 · [보안 그룹 자체는 무료](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-security-groups.html) | 15:33:28 삭제 완료 |
| 공인 IPv4 주소 | `54.116.***.***` · 연결 인터페이스 `eni-0171609c3340b01d9` | 서버 생성 중 자동 할당, 개별 시각 미확인 | [공인 주소 할당](https://aws.amazon.com/vpc/pricing/)부터 반환까지 | 종료 후 EC2의 공인 IPv4 칸이 `–`로 바뀜. 고정 주소 미생성 |

### 생성과 종료 요청 기록

AWS CloudTrail의 호출 주체는 `AWSCloudFormation`이었습니다. 같은 인스턴스 ID로 두 요청을 대조했습니다.

| 이벤트 | 시각(KST) | 호출 주체 | 인스턴스 ID |
| --- | --- | --- | --- |
| `RunInstances` | 2026-12-19 15:29:23 | `AWSCloudFormation` | `i-095d03decee1c5467` |
| `TerminateInstances` | 2026-12-19 15:33:05 | `AWSCloudFormation` | `i-095d03decee1c5467` |

두 요청 간격은 3분 42초입니다. 실제 청구 시간을 이 간격으로 계산하지 않았습니다. `ImportKeyPair`는 15:28:54, `AuthorizeSecurityGroupIngress`는 15:29:15에 기록됐습니다. [SSH 출력과 Python 테스트](run-log.md#2026-12-19-서울-서버-검증)

### 네트워크와 임시 저장소

스택은 15:28:48에 생성 작업을 시작했고 15:33:02에 삭제 작업을 시작했습니다. 위 표의 서버·키페어·보안 그룹과 아래의 네트워크 7개가 모두 `DELETE_COMPLETE`로 기록됐습니다. S3는 별도로 조회했습니다.

| 자원 | 식별자 | 생성 시각 | 과금 시작 시점 | 정리 후 조회 결과 |
| --- | --- | --- | --- | --- |
| VPC | `vpc-0a0fdb01d1f01c68a` | 15:29:06 | 기본 네트워크 자체 추가 요금 없음 | 15:33:47 삭제 완료 |
| 인터넷 게이트웨이 | `igw-0b045cbb6de61f17a` | 15:29:10 | 생성 자체 무료, 데이터 전송 별도 | 15:33:31 삭제 완료 |
| 게이트웨이 연결 | `Attach` · 위 VPC와 게이트웨이 | 15:29:10 | 연결 자체 무료 | 15:33:29 삭제 완료 |
| 서브넷 | `subnet-091c76153d3029e24` | 15:29:11 | 별도 요금 없음 | 15:33:45 삭제 완료 |
| 라우팅 테이블 연결 | `rtbassoc-0d923480810d26da2` | 15:29:13 | 별도 요금 없음 | 15:33:43 삭제 완료 |
| 라우팅 테이블 | `rtb-0db47c74f40cbac4e` | 15:29:19 | 별도 요금 없음 | 15:33:45 삭제 완료 |
| 인터넷 경로 | `Internet` · 위 테이블의 기본 경로 | 15:29:21 | 경로 자체 무료 | 15:33:28 삭제 완료 |
| CloudFormation 스택 | `codyssey-m31-py311-dec19` | 15:29:37 | 구성 자원별 요금 적용 | 15:33:47 삭제 완료 |
| S3 버킷과 템플릿 | 전용 버킷 1개, 템플릿 1개 (버킷명 비공개) | 버킷 15:27:44, 객체 15:27:58 | 요청 및 객체 저장부터 사용량 기준 | 객체 삭제 후 빈 버킷 삭제, 일반 버킷 0개 |

[12월 18일 실습으로 이동](#전용-사용자-재검증-정리와-과금-확인) · [12월 18일에 조회한 월간 청구 자료](#자원별-청구-시작-시각-재조회)

## 전용 사용자 재검증 정리와 과금 확인

강준권 · 2026-12-18 · 서울 `ap-northeast-2` · 한국 시간(KST, UTC+9)

**서버를 종료한 뒤 디스크와 공인 주소도 따로 확인했습니다.** 아래 생성 시각은 AWS CloudFormation의 `CREATE_COMPLETE` 이벤트 기준입니다. 과금 시작 시점은 각 서비스의 요금 적용 조건입니다. 개별 청구서에서 초 단위 시작 시각을 확인한 것은 아닙니다.

| 자원 | 식별자 | 생성 시각 | 과금 시작 시점 | 정리 후 조회 결과 |
| --- | --- | --- | --- | --- |
| EC2 인스턴스 | `i-09bceb320ba80fb86` · t3.micro | 02:38:09 | 유료 · [실행 상태](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-instance-lifecycle.html)(`running`) 진입부터. SSH 접속 전에도 발생 | 02:40:19 삭제 완료, 콘솔에서 **종료됨** 확인 |
| 키페어 | `codyssey-mission31-audit-seoul` | 02:37:28 | 해당 없음 · EC2 키페어 등록 자체에 별도 요금 없음 | 02:40:21 삭제 완료. 작업 PC의 임시 키 파일도 남아 있지 않음 |
| EBS 볼륨 | `vol-0cd112415198aa5e3` · 암호화 gp3 8 GiB | EC2와 함께 생성, 별도 완료 시각 미확보 | 유료 · [저장 공간 할당](https://aws.amazon.com/ebs/pricing/)부터 해제까지. 서버를 중지해도 보유 중이면 발생 | 종료 시 삭제 설정, 서울 볼륨 **0건** 재확인 |
| 보안 그룹 | `sg-05121b70e45bd85bf` · TCP 22, 접속 PC 한 곳(/32) | 02:37:49 | 해당 없음 · [그룹 자체는 추가 요금 없음](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-security-groups.html) | 02:40:21 해당 그룹 삭제 완료. 기본 그룹은 대상에서 제외 |
| 공인 IPv4 주소 | 자동 할당 주소 비공개 · 연결 인터페이스 `eni-08e4828dca4e1d7e0` | 자동 연결, 별도 할당 시각 미확보 | 유료 · [공인 주소 할당](https://aws.amazon.com/vpc/pricing/)부터 반환까지. 고정 주소는 만들지 않음 | 인스턴스 종료됨, 연결된 공인 IPv4 없음 |

**표 읽는 법** · 삭제 완료 시각은 AWS 작업이 완료된 시간입니다. 삭제 뒤 목록을 다시 본 시각은 따로 기록하지 않았습니다. 공인 주소와 연결 인터페이스 번호는 서로 다릅니다. 공개본에는 연결 번호만 남겼습니다. 별도 시각이 없는 칸에 서버 시각을 복사하지 않았습니다.

### CloudTrail에서 확인한 생성과 종료 요청

| 이벤트 | 시각(KST) | 사용자 또는 호출 주체 | 인스턴스 ID |
| --- | --- | --- | --- |
| `RunInstances` | 2026-12-18 02:37:57 | `AWSCloudFormation` | `i-09bceb320ba80fb86` |
| `TerminateInstances` | 2026-12-18 02:39:58 | `AWSCloudFormation` | `i-09bceb320ba80fb86` |

생성 요청이 02:37:57에 기록되고 02:38:09에 스택에서 인스턴스 생성 완료를 확인했습니다. 두 시각의 차이는 12초입니다. 어느 쪽도 실제 청구 원장의 시작 시각으로 쓰지 않았습니다. [같은 서버의 SSH와 두 HTTP 응답](run-log.md#ssh와-내부-nginx-확인)

### 함께 생성된 자원

2026-12-19에 서울 CloudFormation에서 삭제된 스택 `codyssey-mission31-audit-seoul`의 이벤트와 리소스 10개를 다시 대조했습니다. 위 표의 서버·키페어·보안 그룹 3개와 아래 네트워크 7개가 모두 `DELETE_COMPLETE`입니다. 디스크와 주소는 EC2가 함께 만든 자원이고, S3와 IAM은 스택 외부에서 따로 정리했습니다.

| 자원 | 식별자 | 생성 시각 | 과금 시작 시점 | 정리 후 조회 결과 |
| --- | --- | --- | --- | --- |
| VPC | `vpc-0e71e786dc350baa7` | 02:37:40 | 기본 네트워크 자체 별도 요금 없음 | 02:40:40 삭제 완료 |
| 인터넷 게이트웨이 | `igw-00d67b4456dfe8284` | 02:37:43 | 생성 자체 별도 요금 없음. 데이터 전송료는 별도 | 02:40:24 삭제 완료 |
| 게이트웨이 연결 | `Attach` · 위 VPC와 게이트웨이 | 02:37:43 | 연결 자체 별도 요금 없음 | 02:40:22 삭제 완료 |
| 서브넷 | `subnet-0268c7f57bb25b322` | 02:37:45 | 별도 요금 없음 | 02:40:38 삭제 완료 |
| 라우팅 테이블 연결 | `rtbassoc-0eca7eecfe36ae216` | 02:37:47 | 별도 요금 없음 | 02:40:36 삭제 완료 |
| 라우팅 테이블 | `rtb-0f9a49530ccf13c0e` | 02:37:53 | 별도 요금 없음 | 02:40:38 삭제 완료 |
| 인터넷 경로 | `Internet` · 위 테이블의 기본 경로 | 02:37:55 | 경로 자체 별도 요금 없음 | 02:40:21 삭제 완료 |
| CloudFormation 스택 | `codyssey-mission31-audit-seoul` | 02:38:11 | 여기서 만든 AWS 기본 리소스별 요금 적용 | 02:40:40 삭제 완료 |
| 임시 S3 버킷과 템플릿 | 템플릿 1개 · 이름 미기록 | 미기록 | 요청 및 객체 저장부터 사용량 기준 | 객체 삭제 후 빈 버킷 삭제, 버킷 0건 |
| IAM 사용자 | `codyssey-mission31-audit` | 미기록 · 02:26 로그인 확인 | 사용자 자체 추가 요금 없음 | 별도 액세스 키 미발급, 사용자 삭제 후 목록 0명 |

[스택 이벤트 읽기](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/view-stack-events.html) · [VPC 요금](https://aws.amazon.com/vpc/pricing/) · [S3 요금](https://aws.amazon.com/s3/pricing/) · [IAM 요금](https://aws.amazon.com/iam/faqs/) · [CloudFormation 요금](https://aws.amazon.com/cloudformation/pricing/)

### 자원별 청구 시작 시각 재조회

2026-12-18 KST, AWS 결제 관리 계정에서 기존 보고서를 다시 조회했습니다.

| 조회 위치 | 조회 결과 |
| --- | --- |
| AWS 결제 및 비용 관리 → 데이터 내보내기 | 생성된 내보내기 0건. 자원 ID가 포함된 CUR 원장 행을 열 수 없었습니다. |
| Cost Explorer → 리소스 필터의 서비스 | 반환된 서비스 목록 0건. |
| AWS 기본 사용 보고서 → EC2 → 2026-12-17~18 → 시간별 CSV | `report-amazonec2-20261217-20261218.csv`의 헤더에 `Resource`, `StartTime`, `EndTime`이 있고 데이터 행은 0건입니다. |

12월 청구서 요약과 비용 화면은 조회 당시 `USD 0.00`을 표시했습니다. 자원별 비용 행과 사용 시작 시각은 위 재조회에서도 확보되지 않았습니다.

| 비용 대상 | AWS에서 확인한 생성·연결과 종료 상태 | 청구 보고서의 실제 사용 시작 시각 |
| --- | --- | --- |
| EC2 `i-09bceb320ba80fb86` | CloudTrail `RunInstances` 02:37:57 KST. 동일 인스턴스 `TerminateInstances` 02:39:58 KST. 콘솔에서 종료됨 재확인 | `lineItem/UsageStartDate` 미확인 |
| EBS `vol-0cd112415198aa5e3` | 부팅 디스크 암호화 gp3 8 GiB. EC2 종료 후 서울 볼륨 목록 0건 | `lineItem/UsageStartDate` 미확인 |
| 자동 할당 공인 IPv4 | ENI `eni-08e4828dca4e1d7e0`에 연결된 주소. 서버 종료 후 연결된 공인 IPv4 없음 | 주소 사용의 청구 행과 `lineItem/UsageStartDate` 미확인 |

자원 ID를 포함한 CUR를 확보하면 실습 계정과 기간을 좁혀 EC2 인스턴스 ID, EBS 볼륨 ID와 공인 IPv4 사용 유형에 해당하는 행을 대조하고, 각 행의 `lineItem/UsageStartDate`와 종료 시각을 UTC로 확인합니다. 시간별 집계 구간의 시작과 종료가 개별 자원의 초 단위 청구 경계를 뜻하는지는 별도 확인합니다. CloudTrail의 생성 요청 시각은 자원 이벤트로 기록합니다. [AWS 사용 시각·리소스 ID 필드 설명](https://docs.aws.amazon.com/cur/latest/userguide/Lineitem-columns.html) · [AWS 비용 보고서 설정](https://docs.aws.amazon.com/cur/latest/userguide/cur-create.html)

#### 실습 계정의 실제 청구 사용량 · 2026-12-18 16:10 KST

AWS `New Project (********8103)` 실습 계정의 결제 및 비용 관리 → 청구서 → 2026년 12월 → 서비스별 요금 → Asia Pacific (Seoul)에서 사용 항목을 직접 펼쳐 확인했습니다. 다음 값은 당시 청구 화면에 표시된 12월 사용량과 요금입니다.

| 비용 항목 | AWS 청구서 사용량 | 표시 단가 | 표시 요금 (USD) |
| --- | ---: | ---: | ---: |
| EC2 온디맨드 Linux `t3.micro` | 0.95 Hrs | USD 0.013/시간 | 0.01 |
| EBS gp3 프로비저닝 저장공간 | 0.01 GB-Month | USD 0.0912/GB-Month | 0.00 |
| 사용 중인 공인 IPv4 | 0.97 Hrs | USD 0.005/시간 | 0.00 |

세 항목 모두 실습 계정의 서울 리전 12월 현재 사용량에 실제로 표시됩니다. 해당 계정은 3-1과 3-2 실습에서 함께 사용했으므로 개별 서버의 단독 사용량으로 환산할 수 없습니다. 청구 화면의 금액은 표시 자릿수로 반올림된 월간 집계이며 크레딧 차감 이후의 개별 비용이나 과금 시작 시각은 이 화면에서 확인할 수 없습니다.

| 세부 시각을 확인하는 경로 | 실습 계정 재조회 결과 |
| --- | --- |
| CUR 2.0 데이터 내보내기 | `bcm-data-exports:ListExports` 액세스 거부. AWS 화면에서 조직 서비스 제어 정책(SCP)의 명시적 거부를 확인했습니다. |
| Cost Explorer · 2026-12-17~18 · 시간별 | 시간별을 선택한 뒤 액세스 거부가 표시되며 비용·사용량 표에 데이터가 없습니다. |
| AWS 기본 사용 보고서 · EC2 | 서비스 선택 후 기간 및 다운로드가 비활성화되어 CSV를 받을 수 없습니다. |

따라서 이번 재조회에는 실제 월간 청구 사용량이 추가로 확보됐습니다. 자원 ID별 `lineItem/UsageStartDate`는 여전히 확보하지 못했습니다. 세부 보고서를 제공할 수 있는 권한이 필요하며, 시간별 CUR 2.0에서 리소스 ID와 사용 시작 시각을 함께 확인하는 방법을 적용할 수 있습니다. [AWS 데이터 내보내기 안내](https://docs.aws.amazon.com/cur/latest/userguide/dataexports-create-standard.html) · [CUR 2.0 리소스 필드 정의](https://docs.aws.amazon.com/cur/latest/userguide/table-dictionary-cur2.html)

### 삭제 후 최종 누락 확인

CloudFormation 스택과 리소스별 삭제 상태, EC2·EBS·공인 IPv4 재조회, S3 버킷 목록, IAM 사용자 목록을 대조했습니다. 고정 Elastic IP는 생성하지 않았습니다.

**최종 정리 판정 · 추적한 실습 자원의 정리 확인 누락 0건.** 개별 과금 시각이나 최종 청구액까지 확정했다는 의미는 아닙니다.

## 이전 실습의 자원 정리

| 자원 | 실제 근거 |
| --- | --- |
| 첫 EC2 `i-0234c0225a2fa1970` | CloudTrail `RunInstances` 2026-12-17 20:44:44 KST, `TerminateInstances` 20:49:11 KST |
| 00:56 KST EC2 `i-0cc498d3ed15eb4f3` | 서울 리전 `ap-northeast-2`, CloudFormation 생성 완료 2026-12-18 00:47:35 KST, 삭제 완료 00:58:17 KST, EC2 콘솔 종료됨 |
| 00:56 KST EBS `vol-00278e6ebff528ab8` | 암호화된 gp3 8 GiB, 종료 시 삭제. 서울 볼륨 목록에서 삭제 확인 |
| 공인 IPv4, 키페어, 보안 그룹, 실습 네트워크 | 스택과 EC2 종료로 정리 확인. 00:56 KST 스택 `codyssey-3-1-final-seoul` 삭제 완료 00:58:38 KST |
| 임시 S3 파일·버킷 | 파일 1개 삭제 후 빈 버킷도 삭제 확인 |

자원별 실제 청구 시작 시각은 청구 원장에서 확인하지 않았습니다. [첫 실습의 상세 정리](../cleanup-checklist.md) · [00:56 KST 실습 증빙](../seoul-gemini-verified.md)
