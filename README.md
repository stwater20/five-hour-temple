# 五小時宮 · The Five-Hour Temple

搖籤、擲筊，看今天 Claude 用哪一句話把你擋在門外。
A Taiwanese temple oracle for the usage-limit and error messages Claude shows.

**中文** → https://five-hour-temple.sectools.tw/ · **English** → https://five-hour-temple.sectools.tw/en/

## 廟裡有什麼

- **求籤**：搖籤筒，再擲筊。聖筊才給籤詩，笑筊重擲，陰筊重抽。五小時內求滿五支，本宮也會擋你。
- **籤詩櫃**：二十四支籤，每支有七言籤詩、白話解釋和出處。貼上你看到的錯誤訊息，就會找到對應的那一格。
- **香爐**：從第一則訊息開始倒數五小時，或照訊息上的重置時間倒數。時間只存在瀏覽器裡。
- **分享**：籤詩可存成圖片，也有自己的連結，例如 `/#q19`。

訊息出自 Claude Code 官方錯誤文件、Claude 支援中心與公開的 GitHub issue。第七籤與第二十二籤來自早期 claude.ai，查無公開出處，籤上有註明。

## 檔案

| 檔案 | 用途 |
|---|---|
| `index.html` | 繁體中文版，籤詩內容都在裡面 |
| `en/index.html` | English version |
| `style.css` | 共用樣式，日夜兩套 |
| `app.js` | 求籤、擲筊、跑馬燈、計時、搜尋、存圖 |
| `og.png` | 分享用縮圖 |
| `robots.txt` / `sitemap.xml` | SEO |

沒有建置流程，沒有依賴。丟到 GitHub Pages 就能跑。

## 加新籤

兩個 HTML 各複製一個 `<li class="drawer">`，改掉內容即可，`app.js` 會自己讀到。

- `id="q25"`、`data-n="25"`：編號，兩邊要一致。
- `data-k`：搜尋用的關鍵字，小寫，用 `|` 分隔。
- 最後把 `已求得 0 / 24` 的總數加一。

看到櫃子裡沒有的訊息，歡迎[開 issue](https://github.com/stwater20/five-hour-temple/issues/new)。

## 授權

MIT。本專案與 Anthropic 無關，不具法律效力，也不會替你增加額度。

由 [SecTools.tw](https://sectools.tw/tools) 供奉，收錄於[神奇無用工具集](https://sectools.tw/tools)。
