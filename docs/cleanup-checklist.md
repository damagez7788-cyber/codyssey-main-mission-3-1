# 클라우드 자원 정리 체크리스트

| 자원 | 실제 근거 |
| --- | --- |
| 첫 EC2 `i-0234c0225a2fa1970` | CloudTrail `RunInstances` 2026-12-17 20:44:44 KST, `TerminateInstances` 20:49:11 KST |
| 최종 EC2 `i-0cc498d3ed15eb4f3` | 서울 리전 `ap-northeast-2`, CloudFormation 생성 완료 2026-12-18 00:47:35 KST, 삭제 완료 00:58:17 KST, EC2 콘솔 종료됨 |
| 최종 EBS `vol-00278e6ebff528ab8` | 암호화된 gp3 8 GiB, 종료 시 삭제. 서울 볼륨 목록에서 삭제 확인 |
| 공인 IPv4, 키페어, 보안 그룹, 실습 네트워크 | 스택과 EC2 종료로 정리 확인. 최종 스택 `codyssey-3-1-final-seoul` 삭제 완료 00:58:38 KST |
| 임시 S3 파일·버킷 | 파일 1개 삭제 후 빈 버킷도 삭제 확인 |

자원별 실제 청구 시작 시각은 청구 원장에서 확인하지 않았습니다. [첫 실습의 상세 정리](../cleanup-checklist.md) · [최종 실습 증빙](../seoul-gemini-verified.md)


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

CloudFormation 리소스, EC2와 EBS 조회 결과, 템플릿 S3, IAM을 대조했습니다. 위에서 추적한 실습 자원 중 정리 확인이 누락된 항목은 없습니다.

### 실제 청구 조회와 과금 개시 판단

AWS 청구 콘솔에서 2026년 12월 청구서 요약 `USD 0.00`을 확인했습니다. 이는 조회 당시 표시 합계이며, 이번 실습 청구 확정액이나 자원별 과금 개시 시각은 아닙니다. 기존 AWS 비용 데이터 내보내기는 0건이라 개별 ID의 `UsageStartDate`를 확보하지 못했습니다. 월별 예산 알림 화면은 유효한 수신 이메일을 요구해 생성하지 못했습니다.

| 비용 대상 | 과금 개시 조건 | 이번 실습의 증빙 |
| --- | --- | --- |
| EC2 | 온디맨드 인스턴스가 실행 상태에 들어갈 때 | 02:37:57은 CloudTrail 생성 요청 시각이며 청구 원장 시작 시각은 미확인 |
| EBS | 볼륨 용량이 프로비저닝될 때 | 부팅 장치에서 8 GiB와 ID 확인. 청구 원장 시작 시각은 미확인 |
| 공인 IPv4 | AWS 리소스에 공인 주소가 할당되어 사용 중일 때 | EC2 자동 할당과 종료 후 주소 해제 확인. 청구 원장 시작 시각은 미확인 |

[AWS EC2 상태와 요금](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-instance-lifecycle.html) · [공인 IPv4 요금](https://aws.amazon.com/vpc/pricing/) · [비용 보고서 사용 시작 시각 정의](https://docs.aws.amazon.com/cur/latest/userguide/Lineitem-columns.html)
