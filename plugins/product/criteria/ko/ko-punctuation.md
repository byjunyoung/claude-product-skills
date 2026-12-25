---
id: ko-punctuation
tier: locale
locale: ko
applies: "Korean copy on a screen"
severity: warning
source: "author's decision, 2026-10; Korean orthography, punctuation appendix, clauses 5 and 15, https://korean.go.kr/kornorms/regltn/regltnView.do?regltn_code=0001"
---

## Rule

Screen copy does not join items with a spaced middle dot or put a dash inside a sentence

## Look at

- A middle dot with a space on each side, joining items: "서울 · 부산 · 대구". Use commas ("서울, 부산, 대구") or separate fields.
- A dash inside a sentence, a title or a short message: "저장 완료 — 목록에서 확인". Reorder it, or make it two pieces of text: "저장했습니다. 목록에서 확인해 주세요."
- A dash that stands alone for an empty value is not a finding.
- The same copy in the spec, if it is quoted there.

## Why

Both marks are carried over from English interfaces and read as translated or machine-written in Korean. The orthography's punctuation appendix sets a middle dot tight against the words on either side and uses it for grouped or paired terms, and gives the dash to a subtitle after a title. It also allows a pair of dashes around a phrase inserted into a sentence, so on dashes this rule is stricter than the orthography: on a screen, a sentence that needs an aside is better split in two.
