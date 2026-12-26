# 國立當機博物館 · National Museum of Crashes

收藏 22 句經典錯誤訊息，21 件為真品。請勿觸摸展品，摸了整個網站會照那件展品的方式當掉。
Twenty-two famous error messages, twenty-one of them genuine. Touch one and the whole site crashes in its style.

**中文** → https://five-hour-temple.sectools.tw/crash-museum/ · **English** → https://five-hour-temple.sectools.tw/crash-museum/en/

## 館藏

- **機械與紙**：第一隻 bug、lp0 on fire、PC LOAD LETTER、找不到鍵盤請按 F1
- **開不了機**：Abort, Retry, Fail?、悲傷麥金塔、Guru Meditation、藍白畫面，以及其他
- **終端機裡**：Segmentation fault、NullPointerException、T_PAAMAYIM_NEKUDOTAYIM、left-pad，以及其他
- **送不到的東西**：404、418、許功蓋、烫烫烫
- **真品與贗品**：三件之中有一件是假的

每件展品都有自己的頁面，寫明這句話的意思、來歷、現在遇到怎麼辦，並附資料來源。
離館前記得領取毀損事故報告書。紀錄只存在你的瀏覽器裡。

## 檔案

以下路徑都以 `crash-museum/` 為起點。

| 檔案 | 用途 |
|---|---|
| `tools/data.py` | 展廳與展品內容（中英） |
| `tools/art.py` | 展品與建築的 SVG |
| `tools/build.py` | 產生所有 HTML、`museum.svg` 和 `sitemap.xml` |
| `tools/og.py` | 產生分享縮圖 `og/*.jpg` |
| `style.css` | 樣式 |
| `app.js` | 22 種當機、工作列、事故報告書、拖曳建築 |

`index.html`、`en/`、`exhibits/` 都是產生出來的，請不要直接改。改完 `tools/` 裡的資料再跑一次：

```bash
python3 crash-museum/tools/build.py
```

只需要 Python 3。分享縮圖另外需要 Chrome 和 Pillow，做法寫在 `tools/og.py` 開頭。

想捐贈一句錯誤訊息，歡迎[開 issue](https://github.com/stwater20/five-hour-temple/issues/new)，請附上出處。

## 授權

程式碼以 MIT 授權。各產品名稱與商標屬於原公司，本館與它們無關，畫面皆為重新繪製。

本館並非國立，也不是博物館。由 [SecTools.tw](https://sectools.tw/tools) 營運。
