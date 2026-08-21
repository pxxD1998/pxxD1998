# pxxD1998

專注於實用型 AI 輔助工程、自動化與開源可靠性工作。

我建立重視可重現性、隱私、測試與明確操作邊界的工具及工作流程，特別關注 Python、JavaScript、Windows／WSL、資料工程與 AI Agent 系統。

*I build practical AI-assisted engineering tools and workflows with an emphasis on reproducibility, privacy, testing, and clear operational boundaries.*

## 精選專案 Selected Projects

| 專案 | 展示能力 |
|---|---|
| [Hermes Update Status Dashboard](https://github.com/pxxD1998/hermes-update-status-dashboard) | 唯讀的 Hermes Agent Dashboard Plugin，具備雙語介面、邊界明確的狀態回報、測試、安全文件，以及安裝與更新說明。 |
| [Taiwan Monthly Revenue Data Workflow](https://github.com/pxxD1998/hma-tw-monthly-revenue-db) | 適合作品集公開的 Python 資料工程流程，包含 Schema 文件、Windows 執行器、可重現處理程序，並刻意分開公開程式與私人完整資料快照。 |
| [Quote Generator](https://github.com/pxxD1998/ecoco-ai-quote-tool-20260702) | 可部署的繁中報價工具，使用 HTML、CSS 與 JavaScript，支援計算、本機歷史紀錄、列印為 PDF，以及公開的 GitHub Pages Demo。 |

## 開源貢獻 Open-source Contributions

### 已直接合併至上游 Merged Upstream

- [nesquena/hermes-webui#6621](https://github.com/nesquena/hermes-webui/pull/6621) — 修正載入 Session 後第一次按 **Jump to response** 時，被過期的置底回呼重新拉回最下方的問題。
- [nesquena/hermes-webui#6307](https://github.com/nesquena/hermes-webui/pull/6307) — 讓過期 Session 的工作區復原先持久綁定至單一權威根目錄，避免 UI 與後續檔案操作使用不同的備援位置。
- [nesquena/hermes-webui#6092](https://github.com/nesquena/hermes-webui/pull/6092) — 在原始碼更新後加入過期 Agent Runtime 阻擋機制，同時保留本機、Gateway、背景工作與優雅降級行為。
- [nesquena/hermes-webui#5926](https://github.com/nesquena/hermes-webui/pull/5926) — 刪除父 Session 時安全連帶刪除其委派 Subagent，同時保留無關或關係不明的 Session lineage。

### 經由其他實作採用或保留 Credit Adopted or Credited

- [nesquena/hermes-webui#6305](https://github.com/nesquena/hermes-webui/pull/6305) — 隔離狀態目錄的子程序探測，避免讀寫真實使用者狀態。原 PR 未直接合併；Collaborator 表示此變更已經由 [Release PR #6332](https://github.com/nesquena/hermes-webui/pull/6332) 發布，並保留 Credit。
- [NousResearch/hermes-agent#54234](https://github.com/NousResearch/hermes-agent/pull/54234) — 提出為 Mixture-of-Agents 角色分別設定 reasoning effort。原 PR 未直接合併；關閉留言表示方向已由合併的 [PR #64631](https://github.com/NousResearch/hermes-agent/pull/64631) 實作，並將此帳號列為最早提出者之一。

### 目前仍開啟的投稿 Open Submissions

- [nesquena/hermes-webui#6923](https://github.com/nesquena/hermes-webui/pull/6923) — 限制 `MEDIA:` 附件 Token 的邊界，避免 Markdown 結尾符號及句尾標點被誤當成檔案路徑。目前 Open，Collaborator 已要求修改。
- [nesquena/hermes-webui#6713](https://github.com/nesquena/hermes-webui/pull/6713) — 依實際尺寸定位大型 Project Picker，並在空間不足時加入內部捲動，使其維持在 Viewport 內。目前 Open，Collaborator 已要求修改。
- [nesquena/hermes-webui#6423](https://github.com/nesquena/hermes-webui/pull/6423) — 隔離不同 New Session 之間尚未送出的文字與瀏覽器暫存檔案，同時保留轉換期間的輸入。目前 Open，Collaborator 已要求修改。
- [NousResearch/hermes-agent#82451](https://github.com/NousResearch/hermes-agent/pull/82451) — 避免新版壓縮模組搭配舊版 `SessionDB` 時，Context Compression 看似執行卻完全沒有壓縮。目前 Open，尚無正式 Review Decision。
- [NousResearch/hermes-agent#72413](https://github.com/NousResearch/hermes-agent/pull/72413) — 避免過期的 Credential Pool Runtime 在寫入 Metadata 時覆蓋磁碟上較新的優先順序。目前 Open，尚無正式 Review Decision。

## 工作原則 Working Principles

- 將測試、Review Finding 與失敗模式視為交付成果的一部分。
- 將公開程式碼與憑證、個資、私人 Log、機器特定狀態分開。
- 記錄安裝、驗證、限制、備份與還原邊界。
- 清楚區分已合併、由其他方案採用，以及仍然 Open 的成果。

## 目前興趣 Current Interests

Python · JavaScript · GitHub 工作流程 · Windows／WSL 自動化 · 資料工程 · AI Agent 工具 · 可靠性與測試隔離
