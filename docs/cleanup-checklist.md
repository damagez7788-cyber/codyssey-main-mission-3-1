# 클라우드 자원 정리 체크리스트

| 자원 | 실제 근거 |
| --- | --- |
| 첫 EC2 `i-0234c0225a2fa1970` | CloudTrail `RunInstances` 2026-12-17 20:44:44 KST, `TerminateInstances` 20:49:11 KST |
| 최종 EC2 `i-0cc498d3ed15eb4f3` | 서울 리전 `ap-northeast-2`, CloudFormation 생성 완료 2026-12-18 00:47:35 KST, 삭제 완료 00:58:17 KST, EC2 콘솔 종료됨 |
| 최종 EBS `vol-00278e6ebff528ab8` | 암호화된 gp3 8 GiB, 종료 시 삭제. 서울 볼륨 목록에서 삭제 확인 |
| 공인 IPv4, 키페어, 보안 그룹, 실습 네트워크 | 스택과 EC2 종료로 정리 확인. 최종 스택 `codyssey-3-1-final-seoul` 삭제 완료 00:58:38 KST |
| 임시 S3 파일·버킷 | 파일 1개 삭제 후 빈 버킷도 삭제 확인 |

자원별 실제 청구 시작 시각은 청구 원장에서 확인하지 않았습니다. [첫 실습의 상세 정리](../cleanup-checklist.md) · [최종 실습 증빙](../seoul-gemini-verified.md)
