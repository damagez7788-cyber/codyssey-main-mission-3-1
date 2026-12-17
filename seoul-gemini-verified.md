# 미션 3-1 최종 실행 및 정리


## 서울 EC2 실제 Gemini 응답

2026-12-18 00:56:42 KST에 서울 EC2의 Python 프로그램에서 Gemini API를 호출했습니다. IMDSv2로 리전과 인스턴스 ID를 확인했습니다.

| 항목 | 실제 확인 값 |
| --- | --- |
| AWS 리전과 가용 영역 | 서울 `ap-northeast-2`, `ap-northeast-2b` |
| EC2 | `i-0cc498d3ed15eb4f3`, Amazon Linux 2023, t3.micro, SSH `ec2-user` |
| API | `gemini-3.1-flash-lite`, HTTP 200, 종료 사유 `STOP` |
| 질문 | 웹 서버가 하는 일을 한국어 한 문장으로 설명해 달라는 요청 |
| 답변 | 웹 서버는 클라이언트의 요청을 받아 웹 페이지나 데이터를 전달하는 역할을 합니다. |

답변 확인 후 EC2 종료와 부팅 EBS `vol-00278e6ebff528ab8` 삭제를 AWS 콘솔에서 확인했습니다. CloudFormation `codyssey-3-1-final-seoul`은 00:58:38 KST에 삭제 완료됐고, 임시 S3 파일과 버킷도 삭제했습니다.
