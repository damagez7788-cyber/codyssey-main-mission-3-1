# 서울 실습 자원별 청구 원장 발췌

강준권 · AWS CUR 2.0 · 2026년 12월 · 서울 리전

12월 29일 15:28 KST에 갱신된 보고서에서 실습 계정 끝자리 `8103`의 사용 내역을 확인했습니다. [18일 정리 결과](cleanup-checklist.md#자원별-청구-시작-시각과-정리-후-재조회-결과)와 [19일 정리 결과](cleanup-checklist.md#자원별-체크리스트)를 같은 자원 ID로 비교할 수 있습니다.

## 청구 원장에 기록된 최초 사용 구간

| 실습일 | 사용 시작 UTC | 사용 종료 UTC | 한국 시간으로 환산한 구간 |
| --- | --- | --- | --- |
| 12월 18일 | 2026-12-17T17:00:00.000Z | 2026-12-17T18:00:00.000Z | 12월 18일 02:00~03:00 |
| 12월 19일 | 2026-12-19T06:00:00.000Z | 2026-12-19T07:00:00.000Z | 12월 19일 15:00~16:00 |

예를 들어 18일 서버 생성 요청은 02:37:57입니다. 원장에는 02:00부터 시작하는 구간에 0.032778시간(약 118초)이 기록됐습니다. 한 시간 전체를 사용했다는 의미가 아닙니다. 이 자료로 초 단위 과금 시작 시각을 역산하지 않았습니다.

## 자원별 사용량과 비용

| 날짜 | 원본 행 | 자원 ID | 사용 유형 | 사용량 | 단위 | 사용료 (USD) |
| --- | ---: | --- | --- | ---: | --- | ---: |
| 12/18 | 613 | i-09bceb320ba80fb86 | APN2-BoxUsage:t3.micro | 0.032778 | Hrs | 0.000426114 |
| 12/18 | 274 | vol-0cd112415198aa5e3 | APN2-EBS:VolumeUsage.gp3 | 0.000412186 | GB-Mo | 0.0000375914 |
| 12/18 | 598 | eni-08e4828dca4e1d7e0 | APN2-PublicIPv4:InUseAddress | 0.037222 | Hrs | 0.00018611 |
| 12/19 | 614 | i-095d03decee1c5467 | APN2-BoxUsage:t3.micro | 0.059167 | Hrs | 0.000769171 |
| 12/19 | 275 | vol-014161ece19a4a6cf | APN2-EBS:VolumeUsage.gp3 | 0.0007168459 | GB-Mo | 0.0000653763 |
| 12/19 | 599 | eni-0171609c3340b01d9 | APN2-PublicIPv4:InUseAddress | 0.065556 | Hrs | 0.00032778 |

Hrs는 시간, GB-Mo는 저장 용량과 보유 기간을 함께 반영한 기가바이트·월입니다. 사용료는 각 행의 `line_item_unblended_cost`입니다. 통신료 등 다른 항목과 크레딧을 제외한 발췌이므로 카드 결제액을 나타내지 않습니다.

## 대조 방법

1. 12월 CUR 파일 `codyssey-m31-usage-dec2026-00001.csv.gz`의 데이터 613건에서 실습 계정과 `line_item_line_item_type = Usage`를 선택했습니다. 첫 줄이 열 제목이므로 마지막 데이터는 614행입니다.
2. `line_item_resource_id`를 서버와 디스크 ID에 맞췄습니다. 공인 IPv4는 네트워크 인터페이스 ARN의 마지막 ID를 CloudTrail의 연결 기록에 맞췄습니다. 계정 번호와 전체 ARN은 공개하지 않습니다.
3. 자원과 `line_item_usage_type`별로 첫 `line_item_usage_start_date`와 `line_item_usage_end_date`를 확인했습니다. 위 6개 조합은 각각 한 행입니다. `line_item_usage_amount`와 `pricing_unit`을 함께 표시했습니다.

[AWS CUR 필드 설명](https://docs.aws.amazon.com/cur/latest/userguide/table-dictionary-cur2-line-item.html)
