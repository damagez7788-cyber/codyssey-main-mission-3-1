# 클라우드 자원 정리 체크리스트

## 전용 사용자 재검증 정리와 과금 확인

2026-12-18 한국 시간 기준, 서울 `ap-northeast-2`에서 다시 검증한 서버는 `i-09bceb320ba80fb86`입니다.

| 자원 | 생성 또는 연결 근거 | 종료·삭제 후 재조회 |
| --- | --- | --- |
| EC2 `i-09bceb320ba80fb86` | CloudTrail `RunInstances` 02:37:57, 주체 `AWSCloudFormation` | 동일 ID의 `TerminateInstances` 02:39:58, 주체 `AWSCloudFormation`. 스택 인스턴스 삭제 완료 02:40:19, EC2 콘솔 종료됨 재확인 |
| 암호화 gp3 8 GiB `vol-0cd112415198aa5e3` | EC2 부팅 볼륨으로 생성, 종료 시 삭제 설정 | 서울 EBS 목록 재조회 결과 볼륨 0건 |
| 공인 IPv4 및 ENI `eni-08e4828dca4e1d7e0` | EC2 공용 서브넷에서 자동 할당·연결, 고정 Elastic IP 생성 없음 | 인스턴스 종료 뒤 공인 IPv4 표시 없음. 주소는 공개 저장소에서 가림 |
| 키페어 `codyssey-mission31-audit-seoul`, 보안 그룹 `sg-05121b70e45bd85bf` | 전용 스택으로 생성, SSH TCP 22는 검증 IPv4 한 개(/32) | CloudFormation에서 두 리소스 모두 02:40:21 삭제 완료 |
| VPC, 서브넷, 인터넷 게이트웨이, 라우팅 및 스택 | 전용 스택 `codyssey-mission31-audit-seoul`, 생성 완료 02:38:11 | 스택 전체 `DELETE_COMPLETE` 02:40:40 |
| 임시 S3 템플릿 | 스튜디오가 템플릿 1개를 올린 실습 버킷 | 객체를 삭제한 뒤 빈 버킷도 삭제. 버킷 목록 0건 재확인 |
| IAM 사용자 `codyssey-mission31-audit` | 이 실습 전용 콘솔 사용자, 별도 API 액세스 키 발급 없음 | 사용자를 삭제하고 IAM 사용자 목록 0명 재확인 |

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

자원 ID를 포함한 CUR를 확보하면 실습 계정과 기간을 좁혀 EC2 인스턴스 ID, EBS 볼륨 ID와 공인 IPv4 사용 유형에 해당하는 행을 대조하고, 각 행의 `lineItem/UsageStartDate`를 UTC로 기록합니다. CloudTrail의 생성 요청 시각은 자원 이벤트로 기록합니다. [AWS 사용 시각·리소스 ID 필드 설명](https://docs.aws.amazon.com/cur/latest/userguide/Lineitem-columns.html) · [AWS 비용 보고서 설정](https://docs.aws.amazon.com/cur/latest/userguide/cur-create.html)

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

**최종 정리 판정 · 위 목록에서 추적한 최신 실습 자원의 정리 확인 누락 0건.**

## 이전 실습의 자원 정리

| 자원 | 실제 근거 |
| --- | --- |
| 첫 EC2 `i-0234c0225a2fa1970` | CloudTrail `RunInstances` 2026-12-17 20:44:44 KST, `TerminateInstances` 20:49:11 KST |
| 00:56 KST EC2 `i-0cc498d3ed15eb4f3` | 서울 리전 `ap-northeast-2`, CloudFormation 생성 완료 2026-12-18 00:47:35 KST, 삭제 완료 00:58:17 KST, EC2 콘솔 종료됨 |
| 00:56 KST EBS `vol-00278e6ebff528ab8` | 암호화된 gp3 8 GiB, 종료 시 삭제. 서울 볼륨 목록에서 삭제 확인 |
| 공인 IPv4, 키페어, 보안 그룹, 실습 네트워크 | 스택과 EC2 종료로 정리 확인. 00:56 KST 스택 `codyssey-3-1-final-seoul` 삭제 완료 00:58:38 KST |
| 임시 S3 파일·버킷 | 파일 1개 삭제 후 빈 버킷도 삭제 확인 |

자원별 실제 청구 시작 시각은 청구 원장에서 확인하지 않았습니다. [첫 실습의 상세 정리](../cleanup-checklist.md) · [00:56 KST 실습 증빙](../seoul-gemini-verified.md)
