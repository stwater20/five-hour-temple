# 五小時宮 · The Five-Hour Temple

搖籤、擲筊，看今天 Claude 用哪一句話把你擋在門外。
A Taiwanese temple oracle for the usage-limit and error messages Claude shows.

**中文** → https://five-hour-temple.sectools.tw/ · **English** → https://five-hour-temple.sectools.tw/en/

## 廟裡有什麼

- **求籤**：搖籤筒，再擲筊。聖筊才給籤詩，笑筊重擲，陰筊重抽。五小時內求滿五支，本宮也會擋你。
- **籤詩櫃**：二十四支籤，每支有七言籤詩、白話解釋和出處。貼上你看到的錯誤訊息，就會找到對應的那一格。
- **香爐**：從第一則訊息開始倒數五小時，或照訊息上的重置時間倒數。時間只存在瀏覽器裡。
- **說明頁**：每一句錯誤訊息都有自己的頁面，例如 [`/errors/session-limit/`](https://five-hour-temple.sectools.tw/errors/session-limit/)，寫明換模型有沒有用、會不會自己恢復、該怎麼做。
- **分享**：籤詩可存成圖片，複製連結會帶到那一句的說明頁。

訊息出自 Claude Code 官方錯誤文件、Claude 支援中心與公開的 GitHub issue。第七籤與第二十二籤來自早期 claude.ai，查無公開出處，籤上有註明。

## 分館：國立當機博物館

收藏 22 句經典錯誤訊息，摸了展品整個網站就會照它的方式當掉：[five-hour-temple.sectools.tw/crash-museum/](https://five-hour-temple.sectools.tw/crash-museum/)。
原始碼在 [`crash-museum/`](crash-museum/README.md)，有自己的產生程式，和廟裡的檔案互不影響。

## 檔案

| 檔案 | 用途 |
|---|---|
| `tools/fortunes.py` | 二十四支籤的內容（中英） |
| `tools/errors.py` | 每句錯誤訊息的說明與解法（中英） |
| `tools/art.py` | 屋頂、龍、窗、神桌、香爐的 SVG |
| `tools/build.py` | 產生所有 HTML 和 `sitemap.xml` |
| `tools/og.py` | 產生分享縮圖 `og/*.jpg`、`og.png` |
| `style.css` | 共用樣式，日夜兩套 |
| `app.js` | 求籤、擲筊、跑馬燈、計時、搜尋、存圖 |
| `scene.js` | 天空、街景、燈籠，純裝飾 |

`index.html`、`en/`、`errors/` 都是產生出來的，請不要直接改。網站本身沒有依賴，丟到 GitHub Pages 就能跑。

## 改內容

改 `tools/` 裡的資料，再跑一次：

```bash
python3 tools/build.py
```

只需要 Python 3。分享縮圖另外需要 Chrome 和 Pillow，做法寫在 `tools/og.py` 開頭。

看到櫃子裡沒有的訊息，歡迎[開 issue](https://github.com/stwater20/five-hour-temple/issues/new)。

## 授權

MIT。本專案與 Anthropic 無關，不具法律效力，也不會替你增加額度。

由 [SecTools.tw](https://sectools.tw/tools) 供奉，收錄於[神奇無用工具集](https://sectools.tw/tools)。
