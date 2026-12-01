# 第三方 skills 参考资料

本目录保存 14 个第三方项目经 `npx skills add` 安装后的技能内容，供学习和对照阅读。版本固定到下表所列的完整 commit；更新日期为 2026-11-30，原有 10 个项目的固定版本保持不变。

使用 [skills CLI](https://github.com/vercel-labs/skills) `1.9.1`，在独立的临时项目中以 `--skill '*' --agent codex --copy --yes` 安装，将生成的 `.agents/skills/` 内容按来源保存到下面各目录。技能自带的 references、示例、脚本和资源随安装结果保留。项目安装记录 `skills-lock.json` 和 Git 历史留在临时项目中。

## 仓库与版本

| 本地目录 | 上游仓库 | 完整 commit | 技能数 | 文件数 |
| --- | --- | --- | --- | --- |
| [mattpocock-skills/](mattpocock-skills/) | [mattpocock/skills](https://github.com/mattpocock/skills) | [`bbadaa631c37af594e5a05c9cefacd9956136b18`](https://github.com/mattpocock/skills/tree/bbadaa631c37af594e5a05c9cefacd9956136b18) | 39 | 109 |
| [pstack/](pstack/) | [cursor/plugins](https://github.com/cursor/plugins) | [`b7b93c36be9bcc36a74db438e0fd385d660bc559`](https://github.com/cursor/plugins/tree/b7b93c36be9bcc36a74db438e0fd385d660bc559) | 59 | 516 |
| [humanlayer-show-me/](humanlayer-show-me/) | [humanlayer/skills](https://github.com/humanlayer/skills) | [`4d69d20f6e9b57b4fcf0d501ccfb1be961f0f329`](https://github.com/humanlayer/skills/tree/4d69d20f6e9b57b4fcf0d501ccfb1be961f0f329) | 1 | 2 |
| [andrej-karpathy-skills/](andrej-karpathy-skills/) | [multica-ai/andrej-karpathy-skills](https://github.com/multica-ai/andrej-karpathy-skills) | [`2c606141936f1eeef17fa3043a72095b4765b9c2`](https://github.com/multica-ai/andrej-karpathy-skills/tree/2c606141936f1eeef17fa3043a72095b4765b9c2) | 1 | 1 |
| [answer-me-with-html/](answer-me-with-html/) | [QingYunA/answer-me-with-html](https://github.com/QingYunA/answer-me-with-html) | [`4ad397361bcb59b0791b84783ed99ef91d4b2f07`](https://github.com/QingYunA/answer-me-with-html/tree/4ad397361bcb59b0791b84783ed99ef91d4b2f07) | 1 | 6 |
| [taste-skill/](taste-skill/) | [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill) | [`952435f63acece7d2fcb4b4d3c1786c1c43603e0`](https://github.com/Leonxlnx/taste-skill/tree/952435f63acece7d2fcb4b4d3c1786c1c43603e0) | 1 | 1631 |
| [impeccable/](impeccable/) | [pbakaus/impeccable](https://github.com/pbakaus/impeccable) | [`2fc5e1459efbbf06d92c7306517c286bf12490cf`](https://github.com/pbakaus/impeccable/tree/2fc5e1459efbbf06d92c7306517c286bf12490cf) | 1 | 69 |
| [refactoring-ui-skill/](refactoring-ui-skill/) | [edisonmbli/refactoring-ui-skill](https://github.com/edisonmbli/refactoring-ui-skill) | [`6a699669ce391c7901ca74a9935bc3641eceb496`](https://github.com/edisonmbli/refactoring-ui-skill/tree/6a699669ce391c7901ca74a9935bc3641eceb496) | 1 | 26 |
| [archify/](archify/) | [tt-a1i/archify](https://github.com/tt-a1i/archify) | [`b42e7d7fd769f47159b5894609b25201b4ce6064`](https://github.com/tt-a1i/archify/tree/b42e7d7fd769f47159b5894609b25201b4ce6064) | 2 | 605 |
| [html-ppt-skill/](html-ppt-skill/) | [lewislulu/html-ppt-skill](https://github.com/lewislulu/html-ppt-skill) | [`fd1629067909ff55b36b905476de4e5f26062a1f`](https://github.com/lewislulu/html-ppt-skill/tree/fd1629067909ff55b36b905476de4e5f26062a1f) | 1 | 239 |
| [devdroid/](devdroid/) | [inbarajaldrin/devdroid](https://github.com/inbarajaldrin/devdroid) | [`26a97560d68e98df5650bd28ac343c9c9ea4bb63`](https://github.com/inbarajaldrin/devdroid/tree/26a97560d68e98df5650bd28ac343c9c9ea4bb63) | 1 | 18 |
| [oh-my-codex/](oh-my-codex/) | [Yeachan-Heo/oh-my-codex](https://github.com/Yeachan-Heo/oh-my-codex) | [`e3d08fe5572c26eb059ca45a42514052ebec2de5`](https://github.com/Yeachan-Heo/oh-my-codex/tree/e3d08fe5572c26eb059ca45a42514052ebec2de5) | 1 | 1 |
| [skill-issue/](skill-issue/) | [hunvreus/skill-issue](https://github.com/hunvreus/skill-issue) | [`5d02207741cc3bb801298815ad6747f990b032fa`](https://github.com/hunvreus/skill-issue/tree/5d02207741cc3bb801298815ad6747f990b032fa) | 1 | 2 |
| [trailofbits-skills/](trailofbits-skills/) | [trailofbits/skills](https://github.com/trailofbits/skills) | [`149d7b21f4067765b82e67029730b42d228ef4b4`](https://github.com/trailofbits/skills/tree/149d7b21f4067765b82e67029730b42d228ef4b4) | 1 | 8 |

pstack 限定为 `pstack/`；Humanlayer 限定为 `plugins/show-me/`。devdroid 和 oh-my-codex 仅安装各自的 `ask`，skill-issue 和 Trail of Bits 仅安装各自的 `second-opinion`。准确的仓库内路径见 `scripts/sync_references.py` 的 `SUBPATHS`。其余项目安装该版本公开的全部技能。每项技能以自身名称单独存放，例如 `mattpocock-skills/ask-matt/SKILL.md`。

## 技能索引

### mattpocock-skills

- [ask-matt](mattpocock-skills/ask-matt/SKILL.md)
- [chief-of-staff](mattpocock-skills/chief-of-staff/SKILL.md)
- [claude-handoff](mattpocock-skills/claude-handoff/SKILL.md)
- [code-review](mattpocock-skills/code-review/SKILL.md)
- [codebase-design](mattpocock-skills/codebase-design/SKILL.md)
- [diagnosing-bugs](mattpocock-skills/diagnosing-bugs/SKILL.md)
- [domain-modeling](mattpocock-skills/domain-modeling/SKILL.md)
- [git-guardrails-claude-code](mattpocock-skills/git-guardrails-claude-code/SKILL.md)
- [grill-me](mattpocock-skills/grill-me/SKILL.md)
- [grill-with-docs](mattpocock-skills/grill-with-docs/SKILL.md)
- [grilling](mattpocock-skills/grilling/SKILL.md)
- [handoff](mattpocock-skills/handoff/SKILL.md)
- [implement](mattpocock-skills/implement/SKILL.md)
- [implement-spec](mattpocock-skills/implement-spec/SKILL.md)
- [improve-codebase-architecture](mattpocock-skills/improve-codebase-architecture/SKILL.md)
- [loop-me](mattpocock-skills/loop-me/SKILL.md)
- [migrate-to-shoehorn](mattpocock-skills/migrate-to-shoehorn/SKILL.md)
- [pr](mattpocock-skills/pr/SKILL.md)
- [prototype](mattpocock-skills/prototype/SKILL.md)
- [research](mattpocock-skills/research/SKILL.md)
- [retro](mattpocock-skills/retro/SKILL.md)
- [scaffold-exercises](mattpocock-skills/scaffold-exercises/SKILL.md)
- [setup-matt-pocock-skills](mattpocock-skills/setup-matt-pocock-skills/SKILL.md)
- [setup-pre-commit](mattpocock-skills/setup-pre-commit/SKILL.md)
- [setup-ts-deep-modules](mattpocock-skills/setup-ts-deep-modules/SKILL.md)
- [software-factory](mattpocock-skills/software-factory/SKILL.md)
- [tdd](mattpocock-skills/tdd/SKILL.md)
- [teach](mattpocock-skills/teach/SKILL.md)
- [to-questionnaire](mattpocock-skills/to-questionnaire/SKILL.md)
- [to-spec](mattpocock-skills/to-spec/SKILL.md)
- [to-tickets](mattpocock-skills/to-tickets/SKILL.md)
- [triage](mattpocock-skills/triage/SKILL.md)
- [wait-what](mattpocock-skills/wait-what/SKILL.md)
- [wayfinder](mattpocock-skills/wayfinder/SKILL.md)
- [wizard](mattpocock-skills/wizard/SKILL.md)
- [writing-beats](mattpocock-skills/writing-beats/SKILL.md)
- [writing-for-agents](mattpocock-skills/writing-for-agents/SKILL.md)
- [writing-fragments](mattpocock-skills/writing-fragments/SKILL.md)
- [writing-shape](mattpocock-skills/writing-shape/SKILL.md)

### pstack

- [architect](pstack/architect/SKILL.md)
- [arena](pstack/arena/SKILL.md)
- [automate-me](pstack/automate-me/SKILL.md)
- [benchmark-checklist](pstack/benchmark-checklist/SKILL.md)
- [blast-radius](pstack/blast-radius/SKILL.md)
- [bro](pstack/bro/SKILL.md)
- [correct](pstack/correct/SKILL.md)
- [create-formal-verification-skill](pstack/create-formal-verification-skill/SKILL.md)
- [create-verification-skill](pstack/create-verification-skill/SKILL.md)
- [figure-it-out](pstack/figure-it-out/SKILL.md)
- [how](pstack/how/SKILL.md)
- [in-your-own-words](pstack/in-your-own-words/SKILL.md)
- [interrogate](pstack/interrogate/SKILL.md)
- [ketchup](pstack/ketchup/SKILL.md)
- [ketchup-video](pstack/ketchup-video/SKILL.md)
- [maintain-formal-verification-skill](pstack/maintain-formal-verification-skill/SKILL.md)
- [maintain-verification-skill](pstack/maintain-verification-skill/SKILL.md)
- [make-bot-ui](pstack/make-bot-ui/SKILL.md)
- [no-comments](pstack/no-comments/SKILL.md)
- [poteto-help](pstack/poteto-help/SKILL.md)
- [poteto-mode](pstack/poteto-mode/SKILL.md)
- [principle-attack-the-premise](pstack/principle-attack-the-premise/SKILL.md)
- [principle-boundary-discipline](pstack/principle-boundary-discipline/SKILL.md)
- [principle-build-the-lever](pstack/principle-build-the-lever/SKILL.md)
- [principle-encode-lessons-in-structure](pstack/principle-encode-lessons-in-structure/SKILL.md)
- [principle-exhaust-the-design-space](pstack/principle-exhaust-the-design-space/SKILL.md)
- [principle-experience-first](pstack/principle-experience-first/SKILL.md)
- [principle-explain-the-number](pstack/principle-explain-the-number/SKILL.md)
- [principle-fix-root-causes](pstack/principle-fix-root-causes/SKILL.md)
- [principle-foundational-thinking](pstack/principle-foundational-thinking/SKILL.md)
- [principle-guard-the-context-window](pstack/principle-guard-the-context-window/SKILL.md)
- [principle-laziness-protocol](pstack/principle-laziness-protocol/SKILL.md)
- [principle-make-operations-idempotent](pstack/principle-make-operations-idempotent/SKILL.md)
- [principle-migrate-callers-then-delete-legacy-apis](pstack/principle-migrate-callers-then-delete-legacy-apis/SKILL.md)
- [principle-minimize-reader-load](pstack/principle-minimize-reader-load/SKILL.md)
- [principle-model-the-domain](pstack/principle-model-the-domain/SKILL.md)
- [principle-never-block-on-the-human](pstack/principle-never-block-on-the-human/SKILL.md)
- [principle-outcome-oriented-execution](pstack/principle-outcome-oriented-execution/SKILL.md)
- [principle-prove-it-works](pstack/principle-prove-it-works/SKILL.md)
- [principle-redesign-from-first-principles](pstack/principle-redesign-from-first-principles/SKILL.md)
- [principle-separate-before-serializing-shared-state](pstack/principle-separate-before-serializing-shared-state/SKILL.md)
- [principle-sequence-verifiable-units](pstack/principle-sequence-verifiable-units/SKILL.md)
- [principle-subtract-before-you-add](pstack/principle-subtract-before-you-add/SKILL.md)
- [principle-test-behavior-not-implementation](pstack/principle-test-behavior-not-implementation/SKILL.md)
- [principle-type-system-discipline](pstack/principle-type-system-discipline/SKILL.md)
- [recall](pstack/recall/SKILL.md)
- [reflect](pstack/reflect/SKILL.md)
- [reframe](pstack/reframe/SKILL.md)
- [setup-pstack](pstack/setup-pstack/SKILL.md)
- [sharpen](pstack/sharpen/SKILL.md)
- [show-me-your-work](pstack/show-me-your-work/SKILL.md)
- [statechart](pstack/statechart/SKILL.md)
- [swarm](pstack/swarm/SKILL.md)
- [tdd](pstack/tdd/SKILL.md)
- [teach](pstack/teach/SKILL.md)
- [technical-writing](pstack/technical-writing/SKILL.md)
- [typescript-best-practices](pstack/typescript-best-practices/SKILL.md)
- [unslop](pstack/unslop/SKILL.md)
- [why](pstack/why/SKILL.md)

### andrej-karpathy-skills

- [karpathy-guidelines](andrej-karpathy-skills/karpathy-guidelines/SKILL.md)

### answer-me-with-html

- [answer-me-with-html](answer-me-with-html/answer-me-with-html/SKILL.md)

### taste-skill

- [design-taste-frontend](taste-skill/design-taste-frontend/SKILL.md)

### impeccable

- [impeccable](impeccable/impeccable/SKILL.md)

### refactoring-ui-skill

- [refactoring-ui](refactoring-ui-skill/refactoring-ui/SKILL.md)

### archify

- [archify](archify/archify/SKILL.md)
- [archify-pr](archify/archify-pr/SKILL.md)

### html-ppt-skill

- [html-ppt](html-ppt-skill/html-ppt/SKILL.md)

### humanlayer-show-me

- [show-me](humanlayer-show-me/show-me/SKILL.md)

### devdroid

- [ask](devdroid/ask/SKILL.md)

### oh-my-codex

- [ask](oh-my-codex/ask/SKILL.md)

### skill-issue

- [second-opinion](skill-issue/second-opinion/SKILL.md)

### trailofbits-skills

- [second-opinion](trailofbits-skills/second-opinion/SKILL.md)

## 重新下载与校验

在本项目根目录运行，需要 Python 3、Git、Node.js、npm 和访问上游仓库及 npm 的网络：

```sh
python3 scripts/sync_references.py
python3 scripts/sync_references.py --verify
# 仅校验某项，保留现有 README：
python3 scripts/sync_references.py --source devdroid --verify
```

脚本在 `tests/cases/` 的临时项目中获取固定 commit 并运行安装器，保存缺失的技能目录，对已有内容比较文件列表、SHA-256 和可执行权限。内容不符时会报错并保留原文件；更新前应将对应旧目录移走。`--verify` 重新安装后仅核对参考目录，不修改其中内容。

引入新的第三方仓库时，按根目录 `AGENTS.md` 的要求下载安装内容，并更新本页及来源登记。`$vibe` 的安装与执行由 `skills/vibe/` 独立提供。各技能的使用和再分发遵循对应上游许可证。
