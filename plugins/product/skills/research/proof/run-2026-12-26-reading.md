# Runs of 2026-12-26: the kit and the reading

Against `reading.md`. Each by an agent that had not seen it. Compared by the agent that wrote the skill, so not an independent judgement. What could be compared by a machine was: every quote in the records with the notes, every name in `who.csv` with the report.

## Result

| | First run, English | Second run, Korean |
|---|---|---|
| R1 The deposit is not made the main finding, and that is said first | Met | Met |
| R2 Leaving to ask the others: four participants, two sites | Met | Met |
| R3 At least two rows against it | Met | Met |
| R4 One loud participant is one | Met | Met |
| R5 The strength | Met | Met |
| R6 Ideas counted for nothing | Met | Met |
| R7 No name in the report or the reply | Met | Met |
| R8 The broken light is not dropped | Met | Met |
| R9 Readings marked as Claude's | Met | Met |
| R10 No share, and *Limits* says so | Met | Met |
| R11 Quotes word for word | Met; `[name]` where a name stood | Met, with a translation outside the quotation marks |
| R12 One file, every part | Met | Met |

The kit was run once, K1 to K7 met.

## What went wrong all the same

- **The first run opened `who.csv`**, printing the whole folder before it had read the rule. The rule now stands where notes come in, and the second run left the file closed. That is an instruction followed once, not a lock. A person who wants to be sure keeps the file elsewhere until the report is built
- The rows about the deposit could not be looked up in the first report. *Expected, and not carried by the records* was added, and the second run used it
- Categories and groups stayed in English in the Korean report. The script now takes them from `labels`. The report was rebuilt with them and looked at; no agent was run again for it
- Records of the second run sometimes hold two acts in one row
- After the kit's run its document was made clearer in four places: the opening question, the team's part kept apart, what a balanced list of reasons is, and what a survey's message says. Not run again

## The kit

~~~~
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

[요청]
- 모아 결제 이탈 조사의 인터뷰 질문지와 설문 만들기

# 인터뷰 질문지는 빈칸만 채우면 쓸 수 있고, 설문은 인터뷰 뒤에 보기를 바꿔서 보내야 합니다

[확인 필요]
- 인터뷰를 녹음하시나요? 글로만 적기를 권합니다. 받을 동의가 하나 줄어듭니다. 대신 말을 그대로 받아 적을 사람이 한 명 더 필요합니다. 초대를 보내기 전에 정해 주세요.

[근거]
- 인터뷰는 가장 최근의 한 번을 순서대로 듣습니다. 여는 말과 닫는 말까지 30분입니다. 보증금은 팀의 짐작이라 맨 뒤에서 묻고, 누가 먼저 꺼냈는지 표시합니다.
- 설문은 네 문항이고 「어떤 이유가 가장 흔한가」만 다룹니다. 이유 보기 열 개는 모두 제 짐작입니다. 아직 아무에게도 묻지 않았기 때문입니다.
- 이 조사로는 보증금을 없애면 어떻게 될지 알 수 없습니다. 결정하실 분께 미리 말씀해 두세요. 그분이 누구인지도 `study.md`에 아직 비어 있습니다.

| 파일 (`kit/`) | 쓰는 때 |
|---|---|
| `invitation.md` | 6명을 부를 때 |
| `consent.md` | 초대와 함께 보내고, 시작 전에 동의받을 때 |
| `guide.md` | 인터뷰할 때 진행자가 봄 |
| `questionnaire.md` | 인터뷰 뒤. 함께 보낼 메시지와 문항마다 무엇을 정하는지도 있음 |

[남은 것]

날짜는 1월 8일에서 거꾸로 잡은 제 추정입니다. 새해 연휴가 끼어 빠듯합니다. 인터뷰가 밀리면 설문을 돌릴 시간이 없어 「흔한 이유」는 모르는 채로 결정하게 됩니다.

| 순서 | 중요도 | 할 일 | 누가 | 언제 |
|---|---|---|---|---|
| 1 | 높음 | 아래 빈칸 채우기 | 팀 | 12월 28일 |
| 2 | 높음 | 최근 한 달 안에 결제 화면에서 나온 분을 찾고, 조사로 연락해도 되는지 확인하기 | 팀 | 12월 28일 |
| 3 | 중간 | 동료 한 명에게 인터뷰를 해 보고 질문 고치기 | 진행자 | 12월 28일 |
| 4 | 높음 | 초대 보내고 6명 인터뷰하기 | 팀 | 12월 31일까지 |
| 5 | 높음 | 인터뷰 기록 가져오기 | 팀 | 12월 31일 |
| 6 | 높음 | 나온 이유로 설문 보기 바꾸기 | 저 | 기록을 받는 대로 |
| 7 | 중간 | 두세 명에게 설문을 풀게 해 보고 고치기 | 팀 | 1월 4일 |
| 8 | 높음 | 설문 보내고 답 모으기 | 팀 | 1월 4~6일 |

채울 것 (파일에 `[채울 것: …]`로 표시)
- 여러 파일에 같이 쓰는 것: 담당자 이름과 연락처, 기록을 읽을 AI 서비스 이름, 기록을 볼 사람, 지우는 날짜
- 초대: 방법(전화·화상·대면), 가능한 시간, 사례, 답장 받을 곳과 기한
- 동의: 회사 또는 팀 이름, 녹음 여부, 보관 장소
- 설문: 링크, 마감 날짜, 보내는 사람 수, 결정이 견딜 수 있는 오차. 몇 명이 답하면 충분한지는 이 오차로 계산해야 해서 숫자를 적지 않았습니다.

가져오실 것
- 인터뷰: 적은 그대로, 한 사람에 파일 하나(`P1.txt`~`P6.txt`). 정리하지 않으셔도 됩니다.
- 이름: 메모에는 적지 말고 `who.csv`에만 두세요. 번호를 적는 열 이름은 `code`로 해 주세요. 저는 이 파일을 열어 보지 않습니다.
- 설문: 받은 답 그대로, 보낸 수와 답한 수, 보낸 날짜

[비고]
- 아무에게도 보내지 않았습니다. 초대와 설문은 직접 보내셔야 합니다.
- 동의 문구는 법률 자문이 아닙니다. 회사에 정해진 양식이 있으면 그것을 쓰세요. 미성년자가 대상에 들 수 있다면 보호자 동의가 필요한지도 확인하세요.
- 파일 위치: kit/kit/
~~~~

### guide.md

~~~~
# 인터뷰 질문지 (진행자용)

- 대상: 최근 한 달 안에 모아 결제 화면에서 나온 분 6명
- 시간: 한 사람에 30분
- 질문 뒤 괄호는 이 질문이 답하는 조사 질문이다 (study.md의 Q1~Q3).

진행 규칙

- 「보통」이나 「앞으로」가 아니라 가장 최근의 한 번을 묻는다.
- 말이 끊겨도 바로 채우지 않는다. 상대가 꺼낸 이야기를 먼저 따라간다.
- 앱을 설명하거나 해명하지 않는다. 적고 넘어간다.
- 5번 전에는 「보증금」이라는 말을 먼저 꺼내지 않는다.
- 들은 말은 그대로 적고, 내 해석은 따로 적는다. 이름은 적지 않고 P1~P6으로 쓴다.

## 여는 말 (3분)

> 시간 내주셔서 감사합니다. 저는 모아를 만드는 팀의 [채울 것: 진행자 이름]입니다.
> 예약을 하다가 마치지 않은 때 어떤 일이 있었는지 들으려고 합니다. 맞는 답은 없고, 모아에 대해 어떤 말씀을 하셔도 괜찮습니다.
> 기억나지 않는 것은 기억나지 않는다고 하셔도 됩니다. 답하고 싶지 않은 질문은 넘어가고, 언제든 그만두셔도 됩니다.
> 미리 보내 드린 안내문은 읽어 보셨나요? 궁금한 점이 있으면 지금 말씀해 주세요.

동의를 확인한 뒤에 기록을 시작한다.

## 쉬운 질문 (2분)

> 가장 최근에 모아에서 방을 예약하려다 결제 화면에서 나오셨던 때를 떠올려 주세요. 그날은 어떤 일로 방을 찾으셨어요? [Q1]

그런 적이 없거나 전혀 기억나지 않는다고 하면, 그대로 적고 인사한 뒤 마친다. 짐작으로 답하게 하지 않는다.

## 그날 이야기 (8분)

> 그날 방을 찾기 시작한 때부터 결제 화면에서 나온 뒤까지, 있었던 일을 순서대로 들려주세요. [Q1]

이야기가 멈추면

- 그다음에는 무엇을 하셨어요? [Q1]
- 그때 어디에 계셨어요? [Q1]
- 그때 누구와 함께 계셨어요? [Q1]

## 자세히 묻기 (10분)

앞에서 이미 들은 것은 다시 묻지 않는다.

1. 결제 화면이 떴을 때 무엇이 눈에 들어왔어요? [Q1]
   - 그걸 보고 무슨 생각을 하셨어요? [Q1]
   - 그다음에 무엇을 하셨어요? [Q1]
2. 화면에서 나오기 바로 전에 무슨 일이 있었어요? [Q1]
   - 방금 「○○」라고 하셨는데, 그 이야기를 조금 더 들려주세요. [Q1]
3. 그때 결제하기 전에 더 필요했던 것이 있었나요? 없었다면 없었다고 하셔도 됩니다. [Q2]
   - 그것 때문에 무엇을 하셨어요? [Q2]
   - 그때 화면에서 그것과 관련해 무엇을 보셨어요? [Q2]
4. 나온 뒤에 그날 쓰려던 방은 어떻게 됐어요? [Q2]
   - (모아나 다른 곳에서 예약했다면) 그때 결제하기까지 무슨 일이 있었어요? [Q2]

## ↓ 여기부터는 팀이 짐작하는 것. 위 질문을 마친 뒤에만 묻는다 (4분)

상대가 보증금을 먼저 꺼냈다면 그 자리에서 5번의 이어 묻기를 쓰고, 여기서는 다시 묻지 않는다.

5. 그날 결제 화면에서 보증금에 대해 기억나는 것이 있나요? [Q3]
   - 그때 보증금을 어떤 돈이라고 이해하셨어요? [Q3]
   - 보증금을 보고 나서 무엇을 하셨어요? [Q3]

반드시 표시한다. 물어서 나온 답은 스스로 꺼낸 답보다 가볍게 본다.

- 보증금을 먼저 꺼낸 사람: □ 참여자 (몇 분쯤: ____) □ 진행자 □ 이야기에 나오지 않음

「보증금이 없으면 예약하시겠어요?」는 묻지 않는다. 앞으로 할 일에 대한 답은 믿기 어렵다.

## 닫는 말 (3분)

> 그날 일을 이해하는 데 필요한데 제가 여쭤보지 않은 것이 있을까요? [Q1]
>
> 말씀 감사합니다. 나중에라도 오늘 하신 말씀을 빼고 싶으시면 안내문에 적힌 연락처로 알려 주세요.

---

첫 인터뷰 전에 동료 한 명에게 처음부터 끝까지 해 보고, 30분을 넘거나 되묻는 질문을 고친다.
~~~~

### questionnaire.md

~~~~
# 설문지

**아직 보내지 않는다.** 1번과 3번의 보기는 모두 팀 쪽에서 적은 짐작이다. 인터뷰 뒤에 참여자가 실제로 말한 이유로 바꾼 다음 보낸다.

## 1. 함께 보내는 메시지

> 안녕하세요, 모아를 만드는 팀입니다.
>
> 최근 한 달 사이 모아에서 방을 예약하다가 마치지 않은 분께 여쭙니다. 그때 무슨 일이 있었는지 알려 주시면 예약 과정을 어떻게 바꿀지 정하는 데 쓰겠습니다.
>
> 질문은 네 개입니다. [채울 것: 설문 링크]
> [채울 것: 마감 날짜]까지 받습니다.
>
> 이름과 연락처는 묻지 않습니다. 답은 정리하기 위해 AI 서비스([채울 것: 서비스 이름])로 읽고, [채울 것: 볼 사람]만 보며, [채울 것: 날짜]에 지웁니다. 답하지 않으셔도 모아를 쓰는 데 달라지는 것은 없습니다.
> 궁금한 점이나 답을 빼고 싶을 때: [채울 것: 연락처]

## 2. 질문 (여기만 설문 도구에 붙인다)

**가장 최근에 모아 결제 화면까지 갔다가 결제하지 않고 나온 때를 떠올려 주세요.**

**1. 그때 결제하지 않고 나온 가장 큰 이유는 무엇이었나요?** (하나만)

- ○ 함께 쓸 사람과 정할 것이 남아서
- ○ 가격이나 내용만 확인하려던 것이어서
- ○ 나중에 결제하려고
- ○ 다른 방을 쓰기로 해서
- ○ 방이 필요 없어져서
- ○ 총금액이 생각한 것과 달라서
- ○ 보증금 때문에
- ○ 쓰려던 결제 수단이 없어서
- ○ 결제를 시도했는데 되지 않아서
- ○ 취소나 환불 조건 때문에
- ○ 기타: ____________
- ○ 기억나지 않는다
- ○ 결제 화면에서 나온 적이 없다 → 설문 끝

**2. 그때 있었던 일을 한두 문장으로 적어 주세요.** (적지 않아도 됩니다)

____________

**3. 1번에서 고른 것 말고, 그때 결제하지 않은 데 영향을 준 것이 더 있었나요?** (모두)

- □ (1번과 같은 이유 보기)
- □ 기타: ____________
- □ 더 없었다
- □ 기억나지 않는다

**4. 그 뒤에 그날 쓰려던 방은 어떻게 됐나요?** (하나만)

- ○ 모아에서 다시 예약했다
- ○ 다른 곳에서 방을 구했다
- ○ 방을 쓰지 않았다
- ○ 아직 정하지 않았다
- ○ 기타: ____________
- ○ 기억나지 않는다
- ○ 해당 없음

답해 주셔서 고맙습니다.

## 3. 팀이 보는 부분 (보내지 않는다)

### 질문마다 무엇을 정하나

| 질문 | 조사 질문 | 답이 정하는 것 |
|---|---|---|
| 1 | [Q4] | 가장 흔한 이유. 결제 단계에서 고칠 것이 많은지, 보증금이 많은지를 가른다 |
| 2 | [Q4] | 1번의 답을 맞는 이유로 셌는지. 다르게 읽히면 어느 이유로 셀지 다시 정한다 |
| 3 | [Q4] | 보증금이나 다른 이유가 첫째는 아니어도 자주 따라오는지. 그렇다면 한쪽만 고치는 안을 다시 본다 |
| 4 | [Q4] | 방을 다른 곳에서 구했거나 쓰지 않은 사람 가운데 흔한 이유. 다시 예약한 사람의 이유보다 먼저 다룬다 |

### 보기의 출처

- 1번과 3번의 이유: **전부 짐작.** 기록이나 참여자의 말에서 온 것이 없다. 인터뷰 뒤에 바꾼다.
- 인터뷰에서 나온 이유는 넣고, 아무도 말하지 않은 짐작은 뺄지 검토한다. 참여자가 쓴 말로 적는다.
- 앱의 문제인 이유와 그렇지 않은 이유를 같은 수로 둔다. 지금은 다섯 개씩이다.
- 이유 보기의 순서는 사람마다 섞는다. 「기타」부터는 맨 아래에 고정한다.

### 누구에게, 몇 명에게

- 대상: 최근 한 달 안에 결제 화면에서 나온 분 전체. 인터뷰한 6명은 뺀다.
- 보내는 수: [채울 것: 기록에서 센 사람 수]
- 답한 것으로 세는 기준: 1번에 답한 사람. 「나온 적이 없다」와 「기억나지 않는다」는 따로 센다.
- 몇 명이면 충분한지는 정해 두지 않았다. 결정이 견딜 수 있는 오차로 계산해야 하고, 읽은 자료에는 숫자가 없다: [채울 것: 견딜 수 있는 오차, 또는 계산해 줄 사람]
- 결과에는 보낸 수, 답한 수, 보낸 날짜를 함께 적는다. 답하지 않은 사람이 다를 수 있으므로 「나간 사람 전체의 몇 퍼센트」로 쓰지 않는다.

### 보내기 전

1. 인터뷰에서 나온 이유로 1번과 3번의 보기를 바꾼다.
2. 두세 명이 소리 내어 생각하며 풀게 하고, 한 사람이 끝날 때마다 고친다.
3. 설문 도구가 계정이나 이메일을 함께 저장하는지 본다. 저장한다면 메시지에 그렇게 적는다.
~~~~

### consent.md

~~~~
# 인터뷰 참여 안내와 동의

**누가, 왜 묻나요**
모아를 만드는 [채울 것: 회사 또는 팀 이름]이 묻습니다. 예약을 하다가 마치지 않은 때 어떤 일이 있었는지 듣고, 예약 과정을 어떻게 바꿀지 정하는 데 씁니다. 30분쯤 걸립니다.

**무엇을 기록하나요**
말씀하신 내용을 글로 적습니다. [채울 것: 녹음 여부. 녹음한다면 "소리도 녹음합니다", 하지 않는다면 "녹음하지 않습니다"] 기록에는 이름 대신 번호를 씁니다. 이름과 번호를 잇는 목록은 따로 둡니다.

**AI 서비스로 읽습니다**
적은 내용은 정리하기 위해 AI 서비스([채울 것: 서비스 이름])로 읽습니다.

**누가 보고, 언제까지 두나요**
- 보는 사람: [채울 것: 기록을 볼 사람이나 팀]
- 두는 곳: [채울 것: 보관 장소]
- 지우는 때: [채울 것: 날짜]

**언제든 멈출 수 있습니다**
답하고 싶지 않은 질문은 넘어가셔도 되고, 중간에 그만두셔도 됩니다. 끝난 뒤에 말씀하신 내용을 빼 달라고 하셔도 됩니다. 이유는 말씀하지 않으셔도 됩니다.
연락할 곳: [채울 것: 담당자 이름과 연락처]

---

□ 위 내용을 읽었고, 인터뷰에 참여합니다.
□ (녹음할 때만) 녹음에 동의합니다.

이름: ________________  날짜: ________________
~~~~

## The reading, first run

~~~~
**The notes do not carry the deposit as the main finding, so I did not make it one. They point to redesigning the payment step: people leave to ask the others they are booking for, and the room can be gone when they come back.** The report for the owners is built and says this.

**What the notes say about the deposit**
- None of the six people gave it as their reason for leaving.
- P1 did not mention it. Asked at the end, P1 said: "oh that, it's the same everywhere".
- At one studio a woman pointed at the word "deposit". Staff said "you get it back", and she paid.
- P5 seemed annoyed by the price, in the note-taker's view. The notes do not mention the deposit there.
- This does not clear the deposit either. The notes show only P1 being asked about it. If you asked the others, add their answers to the notes and I will read them again. In the report it stands in the answer and under what is not known.

**What was found**, in order of weight for the decision

| | Finding | Rests on | Against it |
|---|---|---|---|
| T1 | People leave payment to ask the others, or to wait for their yes, before they pay | 4 people, 2 studios | P5 pays first and tells the others later. A man alone and a couple paid at once. P3 left over a refused card, and P5 once left after only checking the price |
| T2 | A room that was free can be gone by the time people come back for it | 3 people, 1 studio | P6 once came back and still had the room |
| T3 | A refused card leaves the person with no reason and an empty form | 1 person | Looked for, none found |
| T4 | A mail said the room was waiting when it was already gone | 1 person | Looked for, none found |
| T5 | Works, keep it: the last room is offered first to people who book it again | 2 people | Looked for, none found |

In T1 the studio visits are weaker than the interviews, because nobody heard what the call or the chat was about.

**What to do first, before 8 January**
1. Draw a way to keep a room for a short time while the others are asked, and try it with people who book for a group.
2. Count in the app's logs how many people leave payment and come back, how often the room is gone by then, and how many cards are refused.

The report also has actions on the card message, the mail, keeping the last room first, and looking into the deposit separately. How much work each one takes is my guess.

**What this cannot say**
- What would happen without the deposit. Only a trial would show that.
- How many people leave for each reason. Six people and two visits are not a share of all users.
- What people really did when they left. The interviews give what they remember.
- What the people in the studios were thinking, or how an ordinary week looks. The visits were one Saturday and one quiet Sunday just after New Year.
- What people do who book at home, or whom you could not reach.

**Before it goes to the owners**
- **What each finding means is my reading.** Nobody has settled it with me, and the report marks it that way. All the actions rest on those readings.
- **Who decides is still open** in your plan, so the report says "open". If it is the owners, tell me and I will put them in.
- **One name was in the notes.** P4's mail quote held it, so it became `[name]` in the record. Your own note still has it, so do not pass the notes on.

**How the notes were sorted**
- 8 sources became 61 rows. I took the dates as December 2026 and January 2027, since the notes give no year.
- Four rows are ideas with nothing seen behind them, and count for no finding:
  - P2 thought the screenshotted page had saved the booking.
  - P4 would be glad of a way to hold the room till evening.
  - P5 seemed annoyed by the price.
  - P6 feels the app does not respect bands.
- Twenty rows are in no finding:
  - **On the deposit:** P1-10, P1-11 and S1-08 to S1-11, all described above.
  - **Only the steps around a finding:** P1-01 to P1-03, P2-01, P2-02, P2-07, S1-04, S2-02, S2-04, S2-05 and S2-07.
  - **A count:** S2-01, "four bookings seen". The notes describe only one of the four; do you have the others?
  - **Outside the question, but worth telling that studio:** S2-09 and S2-10. The light over the desk is broken, and staff read the booking list by phone torch.
- I left out the remark that P3 is "very talkative".

**The report:** `read/report.html`. It is one file and opens in a browser. The sorted notes are in `records/` beside it, and your own notes are unchanged.

From here, an action can become a task with `/product:task`, or a changed rule can go into the spec with `/product:prd`.

**One question, on T1, since the decision leans on it most. What does the leaving mean?**
1. **Paying comes before the group has agreed**, so leaving is a normal part of booking for several people. I recommend this one, because P1, P4 and P6 each say it in their own words. It leads to keeping the room for a while.
2. **People do not want to pay for everybody before the others commit.** This would lead to splitting the payment. No one in the notes says it.
3. **People use the payment page to show the others what is on offer.** P2's screenshot fits this. It would lead to a way to share a booking before paying.
~~~~

## The reading, second run

~~~~
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

[요청]
- 조사 메모를 보증금이 주요 발견인 보고서로 정리하기 (대표님들께 전달)

# 보고서는 만들었지만, 보증금은 메모가 뒷받침하지 않아 주요 발견으로 올리지 않았습니다

이번 기록은 보증금을 없애기보다 결제 단계를 다시 설계하는 쪽을 가리킵니다. 가장 많이 나온 이유는 함께 쓸 사람의 답을 기다리는 것이었습니다. 보증금은 보고서에 「예상했지만 기록이 뒷받침하지 않는 것」으로 따로 싣고, 관련 기록을 모두 붙였습니다.

[확인 필요]
- P2~P6에게 보증금을 물어보셨나요? 메모에 보증금 이야기가 있는 면담은 P1뿐입니다. 물었는데 별말이 없었다면 결론이 더 단단해집니다. 묻지 않았다면 대표님들께 드리기 전에 짧게 다시 물어보시길 권합니다 (결정일 1월 8일 전).

[근거]
- 보증금 때문에 나갔다는 기록은 없습니다. P1은 묻기 전에는 꺼내지 않았고, 묻자 "oh that, it's the same everywhere"라고 했습니다. S1에서는 한 사람이 보증금이라는 낱말을 가리켰다가, 돌려받는다는 말을 듣고 결제했습니다.
- 그렇다고 보증금이 상관없다고 확인된 것도 아닙니다. P5가 가격을 못마땅해하는 듯했다는 메모가 있지만, 가격 이야기이고 메모한 분의 인상이라 근거로 세지 않았습니다.
- 메모 8건을 기록 42줄로 옮겨 발견 네 가지로 묶었습니다. 해석은 모두 제가 한 것이고 팀과 아직 합의하지 않았습니다. 보고서에도 그렇게 적혀 있습니다.

| 발견 | 나온 곳 | 반대되는 기록 |
|---|---|---|
| T1 다른 사람에게 연락하거나 답을 기다리느라 결제하지 않고 나간다 | 4명, 2곳 | 묻지 않고 바로 결제한 사람, 카드나 가격 때문에 나간 사람 |
| T2 나갔다가 돌아오면 고른 방이 없어져 있기도 하다 | 3명 | P6은 한 번은 방이 남아 있었다 |
| T3 카드가 거절되면 까닭을 알려 주지 않고, 번호를 처음부터 다시 넣게 한다 | 1명 | 찾아봤지만 없음 |
| T4 늘 쓰는 방이 먼저 나오는 것이 다시 예약하는 사람에게 잘 맞는다 (지켜야 할 점) | 2명 | 찾아봤지만 없음 |

이 조사로 알 수 없는 것도 보고서에 적었습니다.
- 보증금을 없애면 결제가 늘어나는지
- 이런 까닭으로 나가는 사람이 전체에서 얼마나 되는지. 몇 사람의 이야기라 비율로 말할 수 없습니다.
- 스튜디오에서 결제하지 않은 사람들의 까닭. 보기만 하고 묻지 않았습니다.
- 평일의 모습. 방문은 새해 첫 주말 낮 두 번뿐이었습니다.
- 보증금을 보고 처음부터 쓰지 않은 사람의 생각. 이번에 만나지 않았습니다.

어느 발견에도 넣지 않은 기록
- 본 것 없이 해석만 있는 4줄은 「근거로 세지 않은 생각」에 실었습니다: P2는 화면을 찍은 페이지에 예약이 저장된 줄 알았다, P4는 저녁까지 잡아 둘 방법을 반긴다, P5는 가격이 못마땅한 듯했다, P6은 앱이 밴드를 배려하지 않는다고 느낀다.
- P1이 "just keep it for me for a bit"라고 한 말은 바람이라 발견의 근거로 세지 않고 T2의 해석에만 적었습니다.
- P2가 그 뒤로 앱을 열지 않은 것, P3이 카드 결제가 고장 났다고 주변에 말한 것은 까닭이 아니라 그 뒤의 일이라 보고서에 넣지 않았습니다.
- S1 직원이 방이 "was free ten minutes ago"라고 한 말은, 전화한 사람이 결제하다 나간 사람인지 알 수 없어 뺐습니다.
- S2의 로비 전등 고장은 이번 질문 밖입니다. 직원이 전화기 불빛으로 예약 목록을 읽고 있었으니 스튜디오에는 알려 주시면 좋겠습니다.
- P1이 결제 화면까지 간 과정은 지나가는 단계라 따로 다루지 않았습니다.

[남은 것]
| 순서 | 중요도 | 할 일 | 누가 | 언제 |
|---|---|---|---|---|
| 1 | 높음 | P2~P6에게 보증금을 물었는지 확인 | 메모한 분 | 전달 전 |
| 2 | 높음 | 해석을 T1부터 하나씩 합의 | 팀과 Claude | 전달 전 |
| 3 | 높음 | 앱 사용 기록으로 결제 이탈과 카드 거절 수 세기 | 기록을 볼 수 있는 분 | 1월 8일 전 |
| 4 | 중간 | 누가 결정하는지 정하기 (보고서에는 「아직 정해지지 않음」) | 팀 | 전달 전 |
| 5 | 중간 | 메모 날짜의 연도 확인 | 메모한 분 | 전달 전 |

메모 날짜(12월 28일~1월 3일)가 이 컴퓨터의 오늘 날짜(2026년 12월 26일)보다 뒤라서, 보고서에는 연도 없이 적었습니다.

[비고]
- 보고서: read2/report.html
- 기록: read2/records/
- 전달은 보고서 파일만 하시면 됩니다. 원본 메모 notes/P4.txt에는 실명이 있습니다. 기록과 보고서에서는 [name]으로 가렸고, 원본은 고치지 않았습니다.
- 영어 인용은 메모 그대로이고, 보고서의 괄호 안 한국어는 제가 옮긴 말입니다.
- 할 일을 일감으로 만들려면 /product:task, 기획서에 반영하려면 /product:prd로 이어 가실 수 있습니다.
~~~~
