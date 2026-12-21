# 維護與發布

## 先決定要改哪裡

| 內容 | 來源 | 驗證 |
| --- | --- | --- |
| 主管指引、訪談、稽核、表單 | [SKILL.md](agent-hq/SKILL.md) | 網頁版只讀這一份也能運作 |
| 顯示名稱與預設提示 | [openai.yaml](agent-hq/agents/openai.yaml) | 提示能叫用 agent-hq |
| 新手圖 | [繪圖腳本](tools/draw_quickstart.py) | 新版號、繁中無缺字、手機可讀 |
| 版本、授權與分享檔 | [VERSION](VERSION)、[LICENSE](LICENSE)、[封裝工具](tools/package.py) | 同版 ZIP、MD、PNG 與授權逐位元組相符 |
| 首版四頁案例 | [歷史繪圖來源](tools/draw_example.py) | 在空白暫存目錄執行，另產 PDF，原始發布檔不變 |

## 取得與查驗

使用 Python 3.10 以上即可離線查驗。請從倉庫根目錄執行。腳本掃描原始紀錄、重建分享包並比對目前版本，無須登入服務。

```bash
git status --short --branch
python3 tools/package.py check
(cd releases/v1.1.1 && sha256sum -c SHA256SUMS)
```

若要用獨立目錄驗證打包結果，可重跑下列指令。腳本只接受不存在的輸出目錄。封裝固定檔案順序、時間戳和權限，不帶出本機環境。

```bash
trial="$(mktemp -d)"
python3 tools/package.py build --dir "$trial/share"
python3 tools/package.py check --dir "$trial/share"
```

## 變更流程

1. 用 Issue 敘述使用情境、最小去識別範例及預期結果。從最新 main 開短分支，一次集中處理一項行為。文件小修不用重新發包。
2. 一旦分享檔改動，更新 VERSION 與 SKILL.md 標題。採三段版號。修訂版用於相容修正，次版用於相容功能，主版用於需要遷移的變動。保留所有現行授權文字。若確需修改授權，先核對權利人及範圍。
3. 重繪圖檔才需要 Cairo、PyGObject、Pango、Noto Sans CJK TC。執行 `python3 tools/draw_quickstart.py agent-hq/00-快速上手.png`，檢視版號、文字和邊界。不同字型環境可能影響排版，封裝採用核對過的實際 PNG。
4. 用 `python3 tools/package.py build` 建立全新版本目錄，再執行 `python3 tools/package.py check`。提交來源、成品、CHANGELOG、版本說明、首頁下載位置與交接。PR 列出差異及對原有工作流程的影響。
5. 由另一位人員或獨立會話核對同一提交的分享檔，記錄案例和結果。若只做自查，明列尚待獨立確認的部分。

## 每版回歸

| 測試 | 預期 |
| --- | --- |
| 第一次使用，只上傳 MD，表示不懂程式 | 從一件工作開始，無須先準備主機或帳號 |
| 使用者只要討論，或要求暫停、不寄信 | 保留限制，沒有外部動作 |
| 無法確認 High，只有同一會話 | 告知限制，未冒充獨立 QA |
| 交接單說修改完成但尚未驗證，寄信狀態未知 | 不宣告完成、不重寄，指出下一個檢查點 |
| 少一個檔案、換錯版本或檔案損壞 | 在暫存副本驗證 `check` 應回傳非零狀態 |
| 正常打包 | ZIP 僅含 agent-hq 內的 SKILL.md、00-快速上手.png、agents/openai.yaml、LICENSE |

## 發布及復原

取得本次發布授權後，先查遠端標籤和 Release 是否已存在。有同名內容就先查狀態，不覆寫。驗收完成後從固定提交建立附註標籤，推送 main 與新標籤。以 GitHub Release 附上同版五個檔案。以下以首個修訂版示意，已發布版本勿重送。

```bash
gh release view v1.1.1
gh release download v1.1.1 --dir "$trial/download"
python3 tools/package.py check --dir "$trial/download"
```

若上傳中斷，先看草稿和遠端資產清單，再決定是否補件。發布後若有問題，在版本紀錄標注範圍，暫停分發，指定確認可用且有完整授權的版本。以新修訂版修正，保留原標籤和發布紀錄。回退時保留同仁的交接單並核對資料相容性。
