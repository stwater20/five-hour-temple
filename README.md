# 五小時宮 · The Five-Hour Temple

求一支籤，看看今天 Claude 會用哪一句話把你擋在門外。
A temple oracle take on the usage-limit messages Claude actually shows.

**中文** → https://stwater20.github.io/five-hour-temple/ · **English** → https://stwater20.github.io/five-hour-temple/en/

九支籤，每一句都是真實出現過的訊息 —— 來自 Claude Code 終端機、claude.ai 網頁與 API 回應。附籤解、所求、行人、失物，以及一個沒有任何實際作用的五小時重置倒數。抽到下下籤請擲筊再問一次。

## 檔案

| 檔案 | 用途 |
|---|---|
| `index.html` | 繁體中文版 |
| `en/index.html` | English version |
| `style.css` | 共用樣式（日／夜兩套主題） |
| `app.js` | 抽籤邏輯、主題切換、倒數、star 數 |
| `og.png` | 分享用縮圖 |
| `robots.txt` / `sitemap.xml` | SEO |

沒有建置流程，沒有依賴。丟到 GitHub Pages 就能跑。

## 加新籤

編輯對應語言 HTML 底部的 `FORTUNES` 陣列：

```js
{ num:"第五十籤", luck:"下籤", tier:"bad",
  text:"實際看到的錯誤訊息",
  verdict:"兩句運勢，第一句斷事，第二句補刀。",
  wish:"所求", wait:"行人", lost:"失物" }
```

`tier` 可填 `good` / `mid` / `bad`，決定籤詩顏色（硃紅／靛藍／墨黑），`bad` 會額外顯示「擲筊再問」那段。

## 授權

MIT。籤詩內容取自真實世界的錯誤訊息，不具法律效力，也不會替你增加額度。

由 [SecTools.tw](https://sectools.tw/) 供奉，收錄於[神奇無用工具集](https://sectools.tw/tools)。
