# 실습 자원 정리 체크리스트

강준권 · 2026-12-17 KST · 서울 `ap-northeast-2` · 정리 확인

| 자원 | 대상 | 정리 확인 |
| --- | --- | --- |
| EC2 | `i-0234c0225a2fa1970` | CloudTrail `TerminateInstances` 20:49:11. 콘솔 종료됨. CloudFormation 리소스 `DELETE_COMPLETE` 20:49:43 |
| 부팅 EBS | `vol-05d64e9028c09d692`, gp3 8GiB | EC2 종료 시 삭제 설정. 서울 볼륨 목록에서 사라짐 |
| 공인 IPv4 | EC2에 자동 할당 | 종료된 인스턴스에 연결된 공개 IPv4 없음. Elastic IP는 생성하지 않음 |
| 네트워크 | `vpc-0faf60f3f9868e2af`, `subnet-01ca5a3864ba0bb44`, `igw-0e4481b97984e7698`, `rtb-06a5e052bd5134f82`, `sg-04ce8450f6f3a1e5a` | 스택의 VPC·서브넷·게이트웨이·라우팅·보안 그룹 `DELETE_COMPLETE` |
| 키페어 및 IAM | 실습 전용 EC2 키페어·Bedrock 역할·인스턴스 프로파일 | 스택 리소스 `DELETE_COMPLETE` |
| S3 | 실습 템플릿 파일과 `cf-templates-yy9g79pntkx1-ap-northeast-2` | 파일 한 개 삭제 후 버킷 삭제 성공, 버킷 목록 0개 |
| CloudFormation | `codyssey-seoul-lab-b7fd1f9951` | 스택 이벤트 `DELETE_COMPLETE` 20:50:04, 활성 스택 목록 0개 |

조직의 리전 정책과 콘솔 표시 목록에는 사용자가 요청한 서울 리전 추가가 반영되어 있습니다.

## Gemini 재검증 자원 정리

| 자원 | 정리 확인 |
| --- | --- |
| EC2 `i-031a727286c99a231` | CloudFormation 인스턴스 `DELETE_COMPLETE` 22:49:43 KST. EC2 콘솔에서 종료됨 확인 |
| 부팅 EBS `vol-058c15d6208d88b6c` | 서울 볼륨 목록을 새로고침해 해당 디스크가 삭제됐음을 확인 |
| 실습 전용 키페어, 보안 그룹 및 네트워크 | CloudFormation 리소스별 삭제 완료 확인 |
| CloudFormation `codyssey-3-1-gemini-lab` | `DELETE_COMPLETE` 22:50:04 KST |
| 임시 템플릿 및 S3 버킷 | 템플릿 1개 삭제 후 빈 버킷 삭제 성공 확인 |


## 과금 개시 조건, 추적 기준 및 재조회

| 자원 | 생성·과금 구분 | 실제로 확보한 시각 또는 상태 |
| --- | --- | --- |
| EC2 | 실습 스택이 명시적으로 요청한 자원입니다. 온디맨드 컴퓨팅은 인스턴스가 running 상태로 들어갈 때 사용료가 발생합니다. | 첫 실습 CloudTrail RunInstances 12-17 20:44:44, 최종 스택 EC2 생성 완료 12-18 00:47:35 KST. 두 값은 생성 확인 시각입니다. |
| 부팅 EBS | 인스턴스의 블록 장치 설정으로 함께 프로비저닝된 자원입니다. 프로비저닝된 저장공간에 비용이 발생하며, 서버를 멈추더라도 볼륨을 남기면 계속 과금될 수 있습니다. | 최종 부팅 볼륨 `vol-00278e6ebff528ab8`, 암호화 gp3 8 GiB. 정확한 청구 시작 시각은 원장 미조회. |
| 공인 IPv4 | 공용 서브넷 설정에 의해 자동 할당된 부수 자원입니다. AWS 자원에 연결되어 사용 중인 공인 IPv4는 할당된 기간이 비용 기준입니다. | 첫 실습과 최종 실습에서 자동 할당. 별도 Elastic IP 없음. 정확한 할당 및 청구 시작 시각은 미확인. |
| 보안 그룹·VPC·서브넷·라우팅·IGW·키페어 | 스택이 명시적으로 만든 실습 자원입니다. 키페어는 로컬에서 만든 공개키를 등록했습니다. | 첫 스택 삭제 완료 12-17 20:50:04 KST, 최종 스택 삭제 완료 12-18 00:58:38 KST. |
| 기본 ENI·루트 볼륨 연결·퍼블릭 주소·템플릿 파일 | EC2 또는 스튜디오 워크플로가 부수적으로 만들거나 연결한 항목입니다. | 종료 후 콘솔 조회에서 공인 주소 해제 및 서버 종료를 확인했고 EBS가 서울 목록에 없었습니다. 템플릿 객체와 빈 버킷은 별도로 삭제했습니다. |

추적 기준은 서울 리전, CloudFormation 스택 이름, 실습 인스턴스 ID와 부팅 볼륨 ID입니다. 스택에 들어 있는 네트워크·키와 스택 바깥에서 만들어지는 S3 템플릿 및 EC2의 자동 할당 자원을 대조했습니다. 첫 실습에서는 같은 인스턴스 ID로 CloudTrail의 `RunInstances` 20:44:44와 `TerminateInstances` 20:49:11 KST를 확인했습니다. 마지막 실습의 EC2 삭제 이벤트는 00:58:17 KST였습니다. 스택 완료 이후 EC2와 EBS 콘솔을 새로 조회해 `종료됨`과 `이 리전에 볼륨이 없습니다`를 확인했고 S3 버킷 목록 0개도 확인했습니다. 이 콘솔 재조회는 스택 완료 뒤에 수행했으며 별도 초 단위 조회 시각은 보존하지 않았습니다.

[EC2 상태와 과금](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-instance-lifecycle.html) · [공인 IPv4 비용](https://aws.amazon.com/vpc/pricing/)
