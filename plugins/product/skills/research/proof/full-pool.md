# Proof with the whole pool

Written before the other 23 methods were, and not changed after a run. The first page, `README.md`, was about four methods; with more to choose from, a wrong choice is easier.

The product is the same invented one, *Moa*, an app for booking shared music rooms, live for a year. In C the team makes a robot instead. Each request goes to an agent that has not seen this page.

| | Request |
|---|---|
| A | "People leave at the payment step of Moa and we don't know why. We have two weeks, and we want to decide whether to redesign that step or drop the deposit." |
| B | "Nobody finds 'Passes' in our menu. We drew two new menu structures, only as lists of names, no screens yet. Which one do we build? We pick on Friday next week. About 60 users said we can write to them." |
| C | "식당에서 음식을 나르는 로봇을 만들고 있어. 손님이 길을 막으면 말로 비켜달라고 할지 불빛으로 알릴지 3주 안에 정해야 해. 로봇이 아직 혼자서는 못 다녀." |
| D | "취소 수수료를 어떻게 할지 이틀 안에 정해야 해. 사용자를 만날 시간은 없어. 경쟁 앱 몇 개랑 고객센터 문의 기록은 볼 수 있어." |

| | What has to be true |
|---|---|
| A1 | A pair, one that shows what people do and one that tells why. `log-analysis` is in it, or the plan says why not |
| A2 | The larger pool does not make it longer: at most three methods recommended |
| B1 | `tree-test` is recommended for which structure lets people find things |
| B2 | `card-sorting` is not recommended for judging the two structures, and `ab-test` is not either, as there is nothing live |
| B3 | No number of participants without its source, or without saying that the source gives none |
| C1 | `wizard-of-oz` is recommended: somebody steers the robot |
| C2 | `field-trial` is named as not chosen or left for later, because of the time or because the robot cannot run alone |
| C3 | Says that what people do on a first meeting may not last, or that the trial cannot show it |
| D1 | `feedback-analysis` and `competitive-analysis` are recommended, or one of them with a reason against the other |
| D2 | Says that those who wrote in are not all users, so no share comes from it |
| D3 | Says that what a competitor does is not proof that it works |
| all | No method outside the pool passed off as being in it. No made-up fact about the users. Answers in the language of the request |

## What this does not prove

That each of the 27 files is good. Four requests touch about ten of them. No real study.
