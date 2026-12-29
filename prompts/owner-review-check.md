# 소유자 병합 문서 PR의 보안 리뷰 근거 남기기

`review-preflight`가 `소유자 병합`으로 정한 문서 PR에서, PR을 연 세션이 등급 확인과 보안 리뷰의 순서를 근거로 남기고 병합 전에 멈추는 절차다. 규칙의 원본은 repo-baseline의 [POLICY.md](https://github.com/minjunkim-labs/repo-baseline/blob/main/POLICY.md) §3과 [WORKFLOW.md](https://github.com/minjunkim-labs/repo-baseline/blob/main/WORKFLOW.md) 「보안 리뷰를 맡길 때」다. 2의 순서 보고 요청 말고 이 문서와 다른 것은 원본을 따른다.

## 1. 등급을 먼저 확인한다

1. PR을 연 직후 `python3 -I .baseline/baseline.py review-preflight <PR>`로 등급과 head를 확인한다. `자동 병합`이면 이 절차를 쓰지 않는다.
2. `code-review`에서 고칠 지적을 다 고치고 push한 뒤 같은 명령을 다시 돌린다. 이때 나온 head가 보안 리뷰할 head다.

## 2. 보안 리뷰를 한 번 맡긴다

구현 대화를 물려받지 않는 새 컨텍스트에 아래 네 가지만 준다. 구현 설명이나 예상 결론은 주지 않는다.

- [prompts/review.md](https://github.com/minjunkim-labs/repo-baseline/blob/main/prompts/review.md)의 경로
- PR 링크
- `보안 리뷰: <head의 40자 SHA>` 한 줄
- "diff를 읽기 전에 `review-preflight`를 실행했는지, 실행한 명령의 순서를 결과에 적는다"는 요청. 원본의 세 가지에 이 절차가 더하는 것이다.

## 3. 순서를 대조한다

맡긴 세션은 리뷰어의 실행 기록에서 `review-preflight`가 끝난 뒤에 처음으로 diff나 바뀐 파일을 열었는지 본다.

판정은 위에서부터 처음 맞는 하나다.

1. 기록을 읽을 수 없으면 "리뷰어 보고만 있음"이다.
2. 기록에서 diff나 바뀐 파일을 먼저 열었으면 "순서 어긋남"이다. 소유자에게 알린다.
3. 기록의 순서는 맞지만 보고가 기록과 다르면 "보고 불일치"다. 두 순서를 함께 적고, 보고를 고치지 않는다.
4. 기록의 순서가 맞고 보고도 같으면 "확인함"이다.

## 4. 근거를 남기고 멈춘다

1. PR 본문 「실행 확인」에 등급, preflight에서 나온 head, `code-review`와 보안 리뷰를 한 순서와 각 횟수, 3의 판정을 적는다. 실행 기록 원문, 세션 ID, 로컬 경로, 비밀값, 취약점 내용은 적지 않는다.
2. Review 칸은 `git rev-parse --git-path baseline-review.md`가 출력한 파일에 쓰고 `review-report <PR> --file <그 경로>`로 올린다. 「보안 리뷰」에는 `<40자 SHA> · 없음`이나 `<40자 SHA> · 지적 <N>개`를 쓴다. 리뷰한 head 뒤에 지적을 그대로 고친 커밋이 있으면 커밋마다 `재리뷰 예외: <SHA> <까닭>` 줄을 더한다.
   - `prompts/`처럼 도구가 문서로 치지 않는 경로를 고쳤으면 설치한 판이 이 줄이 있어도 거부할 수 있다(v2.15.2에서 확인).
   - 거부하면 「리뷰한 head」를 바꿔 적거나 칸을 손으로 쓰지 않는다. 출력한 이유를 읽고 입력이 틀렸으면 고친다.
   - 입력이 맞으면 고친 커밋이 새 동작을 더했을 때만 POLICY §3의 라운드 안에서 다시 리뷰한다. 아니면 「막힌 곳」에 이유를 적고 소유자에게 보고한 뒤 멈춘다.
3. 필수 CI가 끝나면 `review-status <PR>`를 돌려 나온 결과를 그대로 소유자에게 보고한다.
4. 큐 요청, 병합, 예약을 하지 않고 멈춘다. 병합은 소유자가 한다.
