<img src=".github/social-preview.png" alt="product — 기획서부터 나온 화면까지, 디자이너와 기획자를 위한 스킬" width="100%">

# product — 기획서부터 나온 화면까지, 디자이너와 기획자를 위한 스킬

**한국어** · [English](README.md)

디자이너와 기획자를 위한 플러그인 하나입니다. 코드 바깥의 일을 맡습니다. 무엇을 만들지 적고, 화면을 그리고, 둘을 함께 검수하고, 움직이게 만들고, 나온 결과를 확인합니다. Figma가 있으면 이어서 쓰고, 없어도 쓸 수 있습니다.

기준이 뚜렷한 도구입니다. 디자이너 한 사람이 일하고 화면을 판단하는 방식이 기본값이라 설치하면 바로 돌아갑니다. 팀마다 다른 점은 짧은 설정 파일 하나에 적습니다.

**쓰는 데 코드는 필요 없습니다.** Claude에게 말을 걸듯 `/product:review`를 입력하면 말로 답합니다. 실행할 명령이나 고칠 파일이 나오면 Claude에게 넘기면 됩니다.

**설치** — 터미널에 넣거나 Claude에게 그대로 넘깁니다.

```
claude plugin marketplace add byjunyoung/product-skills
claude plugin install product@byjunyoung
```

`fig`나 `pm`을 쓰고 있었다면 이 플러그인이 그 둘을 합친 것입니다: [fig와 pm에서 옮겨 오기](#fig와-pm에서-옮겨-오기).

<details>
<summary>아래에 나오는 말이 낯설다면</summary>

| 말 | 여기서의 뜻 |
|---|---|
| **Claude Code** | Anthropic의 도우미. 터미널, 데스크톱 앱, 편집기에서 돌아갑니다. [claude.com/claude-code](https://claude.com/claude-code)에서 먼저 설치합니다 |
| **플러그인** | Claude Code에 더하는 명령 묶음 |
| **마켓플레이스** | Claude Code가 플러그인을 내려받는 곳. `byjunyoung`이 이 저장소의 것입니다 |
| **스킬** | 명령 하나. `/product:review`처럼 입력합니다 |
| **기획서** | 무엇을 만들지 적은 문서 |
| **판단 기준** | 화면을 판단하는 규칙 하나를 글로 적은 것 |
| **완료 조건** | 일이 끝났을 때 참이어야 하는 것 |
| **설정 파일** | 팀마다 다른 점을 적는 글 파일 하나. 없어도 됩니다 |
| **`null`** | 일부러 비워 둔 설정. 그 값이 필요한 검사는 짐작하지 않고 건너뜁니다 |
| **색 토큰** | 디자인 시스템이 함께 쓰는, 이름 붙은 색(Figma의 *변수*) |
| **접근 토큰** | 도구의 설정에서 만드는 열쇠. 스킬이 그 도구와 바로 이야기할 때 씁니다 |
| **연결** | Claude에 이어 둔 도구. Notion, Slack, Figma 등 |
| **트래커** | 개발팀이 일감을 두는 곳. GitHub Issues 등 |

</details>

---

## 스킬

일의 단계를 따라 이름을 붙였습니다. 앞 단계가 적은 것을 뒤 단계가 찾아 씁니다.

```mermaid
flowchart LR
    research["research<br/>사람들이 무엇을<br/>왜 하는지"] --> prd
    prd["prd<br/>기획서"] --> wireframe["wireframe<br/>방향을 글로<br/>먼저 맞춤"]
    wireframe --> design["design<br/>화면"]
    prd --> review["review<br/>기획서와 디자인을<br/>함께 검수"]
    design --> review
    review -->|고칠 것| design
    review -->|고칠 일감| task["task<br/>누가 무엇을,<br/>언제 끝난 것인지"]
    prd --> task
    research --> task
    review --> prototype["prototype<br/>눌러 보는 화면"]
    review --> code["code<br/>풀 리퀘스트"]
    code --> qa["qa<br/>시안대로인지,<br/>약속대로인지"]
    task --> qa
    qa -->|결함| task
    qa --> notes["whats-new<br/>바뀐 것마다<br/>GIF 하나"]
```

| 스킬 | 하는 일 |
|---|---|
| `/product:research` | 사용자 조사를 설계해 보고서까지 이어 갑니다. 질문에 맞는 방법을 고르고(인터뷰, 관찰, 사용성 테스트, 기록 세기, 아무도 못 만날 때는 있는 자료 읽기) 인터뷰 질문지나 설문을 만듭니다. 조사하고 온 메모를 주면 본 것과 해석을 나눠 정리합니다. 사람을 만나는 일은 직접 합니다 |
| `/product:prd` | 가진 자료로 기획서를 씁니다. 빈 곳마다 답을 제안하고, 다 쓴 뒤 모순과 빠진 경우를 점검합니다 |
| `/product:task` | 요청, 대화, 검토에서 나온 지적을 일감으로 만듭니다. 완료 조건을 붙이고, 트래커가 있으면 올립니다 |
| `/product:wireframe` | 화면의 모양과 동작을 질문 하나씩으로 맞춥니다. 글로 그린 거친 그림을 함께 보여 줍니다. 아무것도 쓰지 않습니다 |
| `/product:design` | 화면을 그리고 고치는 일을 모두 맡습니다. Figma 페이지나 HTML 파일에 그립니다. 빠진 화면을 채우고, 어디로 이어지는지 표시하고, 색을 토큰에 연결하고, 검수에서 나온 것을 고칩니다 |
| `/product:review` | 기획서와 디자인을 함께 검수하고, 어느 쪽도 고치지 않습니다. 빈틈과 모순, 규칙, 사용성, 한쪽에만 있는 것을 봅니다. 그에 따라 고칠 일감도 알려 줍니다 |
| `/product:prototype` | 시안을 누르고 입력할 수 있는 화면 하나로 만듭니다 |
| `/product:code` | 시안을 제품 코드에 풀 리퀘스트(변경 제안)로 넣습니다 |
| `/product:qa` | 돌아가는 화면을 시안과 일감의 완료 조건에 견줍니다. 확인한 줄마다 사진을 남깁니다 |
| `/product:whats-new` | 가벼운 릴리즈 노트입니다. 배포로 바뀐 것을 쓰는 사람에게 알립니다. 어디가, 누구에게, 무엇을 해야 하는지 적고, 바뀐 것마다 실제 화면을 GIF로 보여 줍니다 |
| `/product:slides` | 문서나 숫자로 발표 자료를 만듭니다. 여러분의 템플릿을 따르고, Figma Slides나 PDF로 저장되는 HTML 파일로 나옵니다 |
| `/product:worklog` | 움직인 일과 정한 일을 하루 한 파일로 적습니다. 나중에 기간을 정해 자기 평가에 쓸 문장으로 바꿉니다 |

어디서 시작해도 됩니다. 기획서가 없으면 `review`는 읽은 기획서가 없다고 밝히고 디자인만 검수합니다. 트래커가 없으면 일감은 폴더 안의 파일이 됩니다.

**묻지 않고 여러분의 도구에 쓰지 않습니다.** Figma, 기획서, 티켓, 브랜치 모두 먼저 보여 주고 go를 기다립니다. `worklog`만 예외입니다. 예약해 두고 돌릴 수 있도록 자기 파일을 여러분 컴퓨터에 바로 씁니다.

### 처음 5분

```
1  설치                                 위의 두 줄
2  /product:review <Figma 페이지, 기획서, 또는 둘 다>  읽기만 하고 고치지 않음
3  보고서 읽기                          지적마다 무엇을 봤고 어떻게 할지 적혀 있음
4  그 보고서로 /product:design          고칠 것을 보여 주고, go라고 하면 고침
```

아직 아무것도 없다면 요청이나 대화, 메일을 붙여 넣고 `/product:task`에 일감으로 만들어 달라고 해 보세요. 아무도 정하지 않은 것이 바로 드러납니다.

### Figma가 있을 때와 없을 때

| | Figma가 있으면 | 없으면 |
|---|---|---|
| `design` | Figma 페이지에 그립니다 | 폴더 안의 HTML 파일에 그립니다. 두 번 누르면 열립니다 |
| `review` | 모든 규칙과 기준을 봅니다 | HTML 파일도 똑같이 봅니다. 컴포넌트 기본값, 색 모드, 배치 안쪽처럼 Figma에만 있는 것은 뺍니다. 그림은 사용성만 봅니다 |
| `prototype` `code` | 페이지를 읽습니다 | HTML 파일이나 그림을 읽습니다. 그림에서 읽은 크기는 어림값입니다 |
| `qa` | 페이지나 그 예전 버전과 견줍니다 | HTML 파일과 견줍니다. 그림에서는 수치를 재지 않습니다 |
| `slides` | Figma Slides | PDF로 저장되는 HTML 파일 |

무엇을 건네는지가 정합니다. 건넨 것이 없으면 연결된 도구를 보고, 어느 쪽으로 하는지 시작하기 전에 말합니다. 나머지 스킬은 디자인이 없어도 됩니다.

---

## `/product:review`가 보는 것

기획서나 디자인, 또는 둘 다 건넵니다. 건네지 않은 쪽은 스스로 찾고 무엇을 찾았는지 말합니다. 판정은 하나입니다. `PASS`, `GATE PASS`(막는 것은 없고 주의가 남음), `BLOCKED` 중 하나입니다.

**기획서.** 함께 참일 수 없는 두 규칙, 아무도 적지 않은 경우, 셀 수 없는 숫자, 시작만 있고 끝이 없는 것, 개발팀이 물을 질문을 봅니다.

**기획서와 디자인 대조.** 기획서에는 있는데 화면에 없는 것, 화면에는 있는데 기획서에 없는 것, 둘이 다르게 말하는 것을 봅니다.

**고칠 일감.** 어느 한쪽이 바뀌어도 일감에는 예전 내용이 남고, 만드는 사람은 일감을 읽습니다. 더는 맞지 않는 줄과 그 이유, 어떻게 바뀌어야 하는지를 적습니다. 실제로 고치는 것은 `/product:task`가 먼저 보여 준 뒤에 합니다. 이 부분은 판정을 바꾸지 않습니다.

**디자인의 규칙.** 스크립트로 재기 때문에 언제 돌려도 답이 같습니다. 아래 표는 Figma 페이지의 것입니다.

| 어디 | 잡는 것 |
|---|---|
| 페이지 | 섹션 밖의 화면, 서로 겹친 화면, 이름이 같은 두 화면, 빠진 빈 상태나 오류 상태 |
| 화면 안 | 잘린 버튼, 손으로 늘인 배치, 두 번 그려진 테두리 |
| 흐름 | 갈 곳이 없거나 다른 화면을 지나는 화살표, 아무 데서도 갈 수 없는 화면 |
| 컴포넌트 | 라이브러리 기본값 그대로 켜져 빈칸이 보이는 스위치 |
| 색 | 토큰이 있는데 손으로 넣은 색 |

<img src=".github/lint-catches.png" alt="멀리서는 잘 보이지 않지만 규칙 검사가 알려 주는 Figma 페이지의 실수" width="100%">

**사용성.** 화면마다 [`plugins/product/criteria`](plugins/product/criteria/README.md)의 기준으로 판단합니다. 만든 사람이 직접 정한 기준이 먼저입니다. 대부분 실제 시안을 고친 데서 나왔습니다. 그다음이 널리 알려진 원칙입니다. 지적에는 어떤 기준인지, 무엇을 봤는지, 어떻게 고칠지, 그대로 두면 어떻게 되는지가 붙습니다. 기준이 없으면 지적하지 않습니다.

| 기준 | 짧게 말하면 |
|---|---|
| `empty-state-group` | 빈 목록의 그림, 안내, 버튼은 한데 모여 있다 |
| `field-name-is-value-name` | 입력칸 이름은 그 값이 다른 곳에서 불리는 이름과 같다 |
| `status-shown` | 무언가를 하고 나면 어떻게 됐는지 화면이 말한다 |
| `way-out` | 무언가를 바꾸는 일은 되돌리거나 취소하거나 나갈 수 있다 |

기준은 끄거나, 막는 등급으로 올리거나, 한 곳만 예외로 두거나, 직접 더할 수 있습니다.

---

## 얼마나 잘 되는지

스크립트가 하는 일은 테스트로 지키고, 고칠 때마다 돌립니다. 에이전트가 판단하는 일은 그럴 수 없어 실행 기록을 남깁니다. 기대하는 결과를 먼저 적어 두고, 그 실행으로 알 수 없는 것도 함께 적습니다.

| 스킬 | 실행 | 어디 |
|---|---|---|
| `review` | 문제를 심어 둔 페이지 | [`review/proof`](plugins/product/skills/review/proof/README.md) |
| `design` | 그 페이지를 고치고 레이어마다 비교 | [`design/proof`](plugins/product/skills/design/proof/README.md) |
| `prd`, `task`, `worklog` | 설정 없이 서로가 적은 것을 찾는지 | [`prd/proof`](plugins/product/skills/prd/proof/README.md) |
| `review` | 문제 18개를 심은 기획서·디자인·일감 다섯 개, Figma 없이 | [`review/proof/together`](plugins/product/skills/review/proof/together/run-2026-12-25.md) |
| `design`, `prototype`, `slides` | 짧은 기획서에서 화면, 움직이는 시제품, 발표 자료까지, Figma 없이 | [`design/proof`](plugins/product/skills/design/proof/without-figma.md) |
| `whats-new` | 바뀐 것 다섯 가지를 적은 공지, 하나는 찍을 화면이 없음 | [`whats-new/proof`](plugins/product/skills/whats-new/proof/README.md) |
| `prototype`, `qa` | 결함을 심은 화면, 그리고 시제품 | [`qa/proof`](plugins/product/skills/qa/proof/README.md) |
| `slides` | 이 설명서로 만든 다섯 장짜리 발표 자료, Figma 기본 템플릿 | [`slides/proof`](plugins/product/skills/slides/proof/README.md) |

모두 규모가 작고, 만든 사람이 꾸민 시험입니다. 잘못된 점도 함께 적었습니다.

---

## 필요한 것

**꼭 있어야 하는 연결은 없습니다.** 모든 스킬이 폴더 안의 파일만으로 일을 끝냅니다.

| | 무엇 | 쓰는 곳 |
|---|---|---|
| **필요한 것** | Claude Code | 전부 |
| | `python3`와 PyYAML(설정을 읽는 작은 부품) | 전부. 없으면 멈추고 무엇을 설치할지 말합니다 |
| **있으면 좋은 것** | Claude in Chrome(브라우저 확장) | Claude가 화면을 열고, 누르고, 사진을 남깁니다. 없으면 컴퓨터에 있는 브라우저를 직접 띄우거나, 여러분이 눌러 보고 본 것을 말해 줍니다 |

하나만 더한다면 브라우저 확장입니다. 나머지는 이미 그 도구로 일하고 있을 때만 연결하면 됩니다.

| 쓰고 있다면 | 어느 스킬 | 있으면 | 없으면 |
|---|---|---|---|
| **Figma**(Anthropic 공식 마켓플레이스의 `figma` 플러그인) | `design` `review` `prototype` `code` `qa` `slides` `wireframe` `prd` `task` | 시안을 Figma에서 읽고 그립니다. 그리려면 편집 좌석이 있어야 합니다 | 폴더 안의 HTML 파일이나 그림 |
| **GitHub**(로그인된 `gh` 명령) | `task` `code` `prototype` `review` `qa` `worklog` `whats-new` | 일감은 이슈가 되고, 코드는 풀 리퀘스트가 됩니다 | 일감은 파일로 둡니다. 코드는 브랜치와 풀 리퀘스트에 넣을 글까지 만듭니다 |
| **Notion** | `prd` `task` `review` `design` `wireframe` `qa` `worklog` `whats-new` | 기획서, 일감, 새 소식을 Notion에 둡니다 | 폴더 안의 파일 |
| **Slack** | `prd` `task` `qa` `worklog` `whats-new` | 링크로 대화를 읽고, 일지에 그날 메시지를 담습니다 | 대화를 붙여 넣습니다. 일지에는 읽지 않았다고 적습니다 |
| **Google Calendar** | `worklog` | 일지에 그날 회의를 담습니다 | 일지에 읽지 않았다고 적습니다 |

하나 더 있습니다. Figma 접근 토큰이 있으면 `qa`가 시안의 예전 버전과도 견줍니다. 없으면 지금 시안을 쓰고 그렇다고 밝힙니다.

설정에 적은 도구가 응답하지 않으면 시작하기 전에 알려 줍니다. 연결할지, 이번에는 파일로 쓸지 묻습니다.

Jira나 Linear 같은 다른 도구를 쓴다면 Claude에게 지원 문서를 써 달라고 하세요. 무엇이 들어가야 하는지는 [`trackers/README.md`](plugins/product/_common/trackers/README.md)에 있습니다. 그전까지는 그 도구 이름에서 멈추고 짐작하지 않습니다.

---

## 설정

없어도 됩니다. 팀에서 다른 점이 있으면 평소 말로 하면 됩니다. "우리 화면 간격은 160이야", "화살표는 검사하지 마", "기획서는 Notion에 있어". Claude가 파일에 적습니다.

```
1  플러그인 기본값              만든 사람이 일하는 방식
2  ~/.claude/product.yaml       내 설정, 모든 프로젝트에 적용
3  ./product.yaml               이 프로젝트의 설정, 가장 우선
```

<img src=".github/config-layers.png" alt="위의 것을 아래 것이 덮는 설정 세 겹과 스킬이 마지막에 읽는 값" width="100%">

- 다른 것만 적습니다. 나머지는 플러그인을 따라갑니다
- `null`은 검사를 끕니다. 줄을 지우면 기본값이 돌아옵니다
- Figma 파일 하나만의 설정은 `files:` 아래에 적습니다
- 이름을 잘못 적으면 멈추고 어디인지 알려 줍니다. 조용히 무시되는 설정은 없습니다

모든 설정은 [`defaults.yaml`](plugins/product/_common/defaults.yaml)에 설명과 함께 있습니다. 주소나 페이지 id처럼 여러분만 채울 수 있는 것은 [`product.example.yaml`](plugins/product/_common/product.example.yaml)에 예시가 있습니다.

팀이 설정을 함께 쓰려면 `product.yaml`을 프로젝트 저장소에 둡니다.

---

## fig와 pm에서 옮겨 오기

둘은 이제 플러그인 하나입니다. 이미 설치한 것은 Claude Code가 이 마켓플레이스를 새로 읽으면 더는 불러오지 못합니다. 목록에서 빠졌기 때문입니다. 파일은 저장소의 [기록](https://github.com/byjunyoung/product-skills/commits/main)에 남아 있습니다.

```
claude plugin marketplace update byjunyoung
claude plugin install product@byjunyoung
claude plugin uninstall fig@byjunyoung
claude plugin uninstall pm@byjunyoung
```

| 전 | 지금 |
|---|---|
| `/pm:prd` | `/product:prd` |
| `/pm:task` | `/product:task` |
| `/fig:sketch` | `/product:wireframe` |
| `/fig:prep` `/fig:draw` `/fig:arrows` `/fig:tokens` | `/product:design` |
| `/fig:lint` | `/product:review`. 사용성과 기획서도 함께 봅니다 |
| `/fig:proto` | `/product:prototype` |
| `/fig:code` | `/product:code` |
| `/fig:design-qa` `/pm:qa` | `/product:qa`. 한 번에 봅니다 |
| `/fig:deck` | `/product:slides` |
| `/pm:log` `/pm:log-review` | `/product:worklog` |
| `/fig:setup` `/pm:setup` | 필요 없습니다. 기본값으로 돌아갑니다 |
| `/pm:release-notes` | `/product:whats-new`. 설정이 줄었고, 연결이 없어도 됩니다 |
| `/fig:handoff` `/fig:sync` `/fig:read` | 없앴고, 대신하는 것은 없습니다 |

`figma-conventions.yaml`과 `pm-conventions.yaml`은 더 읽지 않습니다. 파일이 남아 있으면 돌릴 때마다 알려 줍니다. Claude에게 두 파일을 주고 필요한 것을 `product.yaml`로 옮겨 달라고 하세요. 이름은 대부분 그대로입니다. `task_tracker`는 없어졌고 `task`가 그 일을 합니다.

---

## 이상해 보일 때

<details>
<summary><b>페이지의 거의 모든 것이 지적됩니다.</b></summary>

파일이 기본값과 다른 규칙을 따르고 있습니다. 대개 이름 규칙입니다. 화면 이름을 어떻게 짓고 얼마나 띄우는지 Claude에게 말하거나, 그 검사를 `null`로 끄세요.

</details>

<details>
<summary><b>실행이 멈추고 설정 이름이 나옵니다.</b></summary>

`product.yaml`에 이름이 틀렸거나, 두 번 적혔거나, 함께 적어야 할 것이 빠졌습니다. 어느 파일의 어느 설정인지 나옵니다. 그 줄을 Claude에게 보여 주고 고쳐 달라고 하세요.

</details>

<details>
<summary><b>도구가 "is not supported yet"이라고 나옵니다.</b></summary>

설정에 적은 도구의 설명이 플러그인에 없거나, 지원하지 않는 쪽으로 썼습니다. GitHub는 개발팀이 일감을 따라가는 곳으로, Notion과 파일은 일감을 계획하는 곳으로 들어 있습니다. 빠진 쪽은 Claude에게 지금 연결된 도구를 보고 써 달라고 하세요.

</details>

<details>
<summary><b>트래커 단계의 결과가 비어 있습니다.</b></summary>

`gh`가 트래커를 볼 수 없는 다른 계정으로 로그인된 경우가 많습니다. Claude에게 `gh auth status`를 돌려 달라고 하세요.

</details>

<details>
<summary><b>Figma 토큰이 거절됩니다(401 또는 403).</b></summary>

401은 토큰이 틀렸거나 기한이 지난 것입니다. 403은 `file_content:read` 권한이 없거나 그 계정으로 파일을 열 수 없는 것입니다.

</details>

<details>
<summary><b>업데이트했는데 달라진 것이 없습니다.</b></summary>

설치한 플러그인은 그 버전에 머뭅니다. `claude plugin marketplace update byjunyoung`과 `claude plugin update product@byjunyoung`을 차례로 돌리고 Claude Code를 다시 켜세요.

</details>

<details>
<summary><b>go라고 하지 않았는데 무언가가 쓰였습니다.</b></summary>

`worklog`의 파일이 아니라면 버그입니다. [알려 주세요](https://github.com/byjunyoung/product-skills/issues).

</details>

---

## 바탕에 있는 생각

**판단은 한 곳에서 합니다.** 기획서와 시안의 문제는 `review`만, 나온 화면의 문제는 `qa`만 말합니다. 나머지는 고칩니다. 그래서 다른 스킬을 썼다는 이유로 검사가 빠지지 않습니다.

**규칙 없는 지적은 없습니다.** "어딘가 이상하다"는 지적이 아닙니다. "이 규칙에 어긋나고, 여기가 그렇다"는 확인할 수 있고 반박할 수도 있습니다.

**보지 않은 것을 밝힙니다.** 건너뛴 것을 말하지 않는 보고서는 문제없는 보고서로 읽힙니다.

**빈 설정이 짐작보다 낫습니다.** 규칙을 모르는 것과 어긴 것은 다릅니다. 섞이면 아무도 보고서를 읽지 않습니다.

**꼭 있어야 하는 도구는 없습니다.** 트래커, 디자인 도구, 메신저는 있으면 쓰고, 없으면 폴더 안의 파일이 대신합니다.

Figma에서는 Figma 공식 스킬 위에서 돌아갑니다. 공식 스킬은 화면 안을 그립니다. 이 플러그인은 무엇을 어떤 규칙으로 그릴지, 그린 것이 맞는지를 맡습니다.

---

## 플러그인을 고치는 사람에게

<details>
<summary>저장소 구조와 고친 것을 검사하는 법</summary>

```
.claude-plugin/marketplace.json     여기서 설치할 수 있는 것
plugins/product/
  skills/<name>/SKILL.md            스킬마다 폴더 하나, 긴 문서는 그 옆에
  skills/<name>/proof/              실행 기록
  criteria/                         기준마다 파일 하나
  _common/
    defaults.yaml                   모든 설정과 기본값
    product.example.yaml            팀만 채울 수 있는 설정
    design-source.md                시안이 어디 있고 종류마다 어떻게 읽는지
    connections.md                  연결마다 무엇이 좋아지고, 없으면 무엇이 대신하는지
    from-design.md                  시제품과 풀 리퀘스트가 함께 쓰는 절차
    verification.md                 돌아가는 화면을 확인하는 법
    trackers/  sources/             도구마다 문서 하나: 부르는 법과 못 하는 것
    scripts/                        Figma가 읽거나 이 컴퓨터에서 돌리는 것
docs/design/                        이렇게 만든 이유
tools/verify.py  tools/test/        검사
```

Figma의 실행 공간은 파일을 읽지 못합니다. 그래서 설정을 이 컴퓨터에서 정리해 스크립트와 함께 보냅니다(`resolve-config.py --js <fileKey>`). 설치 위치가 저마다 달라 경로는 `${CLAUDE_PLUGIN_ROOT}`에서 시작합니다.

`bash tools/verify-all.sh`가 모든 검사를 돌리고, 푸시할 때마다 같은 스크립트가 돕니다. 문장을 읽고 아직 맞는 말인지 판단하지는 못합니다. 고친 뒤 무엇을 열어 볼지는 [`CLAUDE.md`](CLAUDE.md)에 있습니다.

</details>

---

김준영 · [LinkedIn](https://www.linkedin.com/in/byjunyoung/) · [Issues](https://github.com/byjunyoung/product-skills/issues) · [MIT License](LICENSE)
