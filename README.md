# pxxD1998

專注於實用型 AI 輔助工程、自動化與開源可靠性工作。

我建立重視可重現性、隱私、測試與明確操作邊界的工具及工作流程，特別關注 Windows／WSL 自動化、資料工程與 AI Agent 系統。

*I build practical AI-assisted engineering tools and workflows with an emphasis on reproducibility, privacy, testing, and clear operational boundaries.*

兩個可以直接打開來玩的：[PC Build Planner](https://pxxd1998.github.io/pc-build-planner/)（台灣 PC 零件選購與估價）、[繁中報價工具](https://pxxd1998.github.io/ecoco-ai-quote-tool-20260702/)（計算、本機歷史、列印 PDF）

目前開放軟體工程與 IT 職缺。

## 精選專案 Selected Projects

<!-- AUTO:PROJECTS START -->
| 專案 Project | 說明 What it does | Demo | 語言 Stack | 最後推送 Last push |
|---|---|---|---|---|
| [pc-build-planner](https://github.com/pxxD1998/pc-build-planner) | 台灣 PC 零件選購與估價的瀏覽器端規劃工具，以 GitHub Actions 定時更新資料並部署到 GitHub Pages。 | [Demo](https://pxxd1998.github.io/pc-build-planner/) | JavaScript | 2026-10-21 |
| [hma-llm-benchmark](https://github.com/pxxD1998/hma-llm-benchmark) | 固定測試框架的 Hermes Agent 基準測試，比較不同 LLM provider、模型與推理設定的表現，附可執行的 Docker 驗證器。 | — | Python | 2026-08-13 |
| [ecoco-ai-quote-tool-20260702](https://github.com/pxxD1998/ecoco-ai-quote-tool-20260702) | 可部署的繁中報價工具，使用 HTML、CSS 與 JavaScript，支援計算、本機歷史紀錄、列印為 PDF，以及公開的 GitHub Pages Demo。 | [Demo](https://pxxd1998.github.io/ecoco-ai-quote-tool-20260702/) | JavaScript | 2026-07-26 |
| [hermes-update-status-dashboard](https://github.com/pxxD1998/hermes-update-status-dashboard) | 唯讀的 Hermes Agent Dashboard 外掛，顯示更新狀態、commit 分類與有界範圍的進度解析。 | — | Python | 2026-07-23 |
| [hma-tw-monthly-revenue-db](https://github.com/pxxD1998/hma-tw-monthly-revenue-db) | 適合作品集公開的 Python 資料工程流程，包含 Schema 文件、Windows 執行器、可重現處理程序，並刻意分開公開程式與私人完整資料快照。 | — | Python | 2026-06-17 |
<!-- AUTO:PROJECTS END -->

## 開源貢獻 Open-source Contributions

### 已直接合併至上游 Merged Upstream

<!-- AUTO:MERGED START -->
*已合併 11 筆 · Merged upstream 11 PRs · newest first*

- [nesquena/hermes-webui#9027](https://github.com/nesquena/hermes-webui/pull/9027) — fix(sessions): surface the reason New Chat could not create a session (merged 2026-11-13)
- [nesquena/hermes-webui#7254](https://github.com/nesquena/hermes-webui/pull/7254) — fix(ui): show actionable media preview errors (merged 2026-10-17)
- [nesquena/hermes-webui#6713](https://github.com/nesquena/hermes-webui/pull/6713) — fix(sessions): keep project picker within viewport (merged 2026-10-17)
- [nesquena/hermes-webui#8058](https://github.com/nesquena/hermes-webui/pull/8058) — fix(updates): clear stale Agent recovery buttons once the conflict or lock is resolved (follow-up to #8040) (merged 2026-10-06)
- [nesquena/hermes-webui#7979](https://github.com/nesquena/hermes-webui/pull/7979) — fix(renderer): end autolink URLs at CJK punctuation (follow-up to #6792) (merged 2026-10-06)
- [nesquena/hermes-webui#8040](https://github.com/nesquena/hermes-webui/pull/8040) — fix(updates): show experimental release notices for Docker installs (merged 2026-10-06)
- [nesquena/hermes-webui#6923](https://github.com/nesquena/hermes-webui/pull/6923) — fix(renderer): bound MEDIA token suffixes (merged 2026-10-01)
- [nesquena/hermes-webui#6621](https://github.com/nesquena/hermes-webui/pull/6621) — fix(chat): prevent first response jump from snapping back (merged 2026-08-14)
- [nesquena/hermes-webui#6307](https://github.com/nesquena/hermes-webui/pull/6307) — fix: recover deleted session workspaces (merged 2026-07-29)
- [nesquena/hermes-webui#6092](https://github.com/nesquena/hermes-webui/pull/6092) — fix: block stale Agent runtime after source updates (merged 2026-07-16)
- [nesquena/hermes-webui#5926](https://github.com/nesquena/hermes-webui/pull/5926) — fix(sessions): cascade delegated subagents on parent deletion (merged 2026-07-14)
<!-- AUTO:MERGED END -->

### 經由其他實作採用或保留 Credit Adopted or Credited

- [nesquena/hermes-webui#6305](https://github.com/nesquena/hermes-webui/pull/6305) — 隔離狀態目錄的子程序探測，避免讀寫真實使用者狀態。原 PR 未直接合併；Collaborator 表示此變更已經由 [Release PR #6332](https://github.com/nesquena/hermes-webui/pull/6332) 發布，並保留 Credit。
- [NousResearch/hermes-agent#54234](https://github.com/NousResearch/hermes-agent/pull/54234) — 提出為 Mixture-of-Agents 角色分別設定 reasoning effort。原 PR 未直接合併；關閉留言表示方向已由合併的 [PR #64631](https://github.com/NousResearch/hermes-agent/pull/64631) 實作，並將此帳號列為最早提出者之一。

### 目前仍開啟的投稿 Open Submissions

<!-- AUTO:OPEN START -->
<details>
<summary>目前開啟 12 筆上游 PR（點開）</summary>

*目前開啟 12 筆 · Open upstream PRs 12*

- [NousResearch/hermes-agent#173676](https://github.com/NousResearch/hermes-agent/pull/173676) — fix(desktop): drop hidden rows' reasoning and tool parts from the hydrated transcript (opened 2026-12-20)
- [NousResearch/hermes-agent#171854](https://github.com/NousResearch/hermes-agent/pull/171854) — fix(agent): treat an explicit default device as the same terminal batch call (opened 2026-12-17)
- [NousResearch/hermes-agent#171765](https://github.com/NousResearch/hermes-agent/pull/171765) — fix(desktop): stop naming a missing main as the repo's default branch (opened 2026-12-17)
- [NousResearch/hermes-agent#169318](https://github.com/NousResearch/hermes-agent/pull/169318) — fix(cli): let an empty profile describe --text clear the description (opened 2026-12-13)
- [NousResearch/hermes-agent#168180](https://github.com/NousResearch/hermes-agent/pull/168180) — fix(desktop): save a blob: image in the renderer, not the IPC bridge (opened 2026-12-11)
- [nesquena/hermes-webui#9334](https://github.com/nesquena/hermes-webui/pull/9334) — fix(composer): keep typed input with its own chat across a New Chat handoff (opened 2026-11-24)
- [nesquena/hermes-webui#7898](https://github.com/nesquena/hermes-webui/pull/7898) — feat(settings): opt-in to start a new chat when deleting the open conversation (opened 2026-09-29)
- [nesquena/hermes-webui#7896](https://github.com/nesquena/hermes-webui/pull/7896) — feat: run /review in the WebUI via the shared review engine (opened 2026-09-29)
- [nesquena/hermes-webui#7894](https://github.com/nesquena/hermes-webui/pull/7894) — fix: require self-contained final replies in the WebUI progress guidance (opened 2026-09-29)
- [nesquena/hermes-webui#7892](https://github.com/nesquena/hermes-webui/pull/7892) — feat: run /refine in the WebUI via the shared review fork (opened 2026-09-29)
- [nesquena/hermes-webui#7824](https://github.com/nesquena/hermes-webui/pull/7824) — feat(sidebar): middle-click the + opens a new conversation in a background tab (opened 2026-09-25)
- [nesquena/hermes-webui#6423](https://github.com/nesquena/hermes-webui/pull/6423) — fix(composer): isolate staged input across new sessions (opened 2026-07-22)

</details>
<!-- AUTO:OPEN END -->

## 工作原則 Working Principles

- 將測試、Review Finding 與失敗模式視為交付成果的一部分。
- 將公開程式碼與憑證、個資、私人 Log、機器特定狀態分開。
- 記錄安裝、驗證、限制、備份與還原邊界。
- 清楚區分已合併、由其他方案採用，以及仍然 Open 的成果。

## 目前興趣 Current Interests

GitHub 工作流程 · Windows／WSL 自動化 · 資料工程 · AI Agent 工具 · 可靠性與測試隔離

<!-- AUTO:FOOTER START -->
*Last refreshed: 2026-12-21 10:22（UTC+8）· 本頁清單由 [GitHub Actions](https://github.com/pxxD1998/pxxD1998/actions/workflows/refresh-profile.yml) 每日自動更新*
<!-- AUTO:FOOTER END -->
