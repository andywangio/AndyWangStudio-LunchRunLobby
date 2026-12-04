# Lunch Run 午餐大逃亡 · v13

下載後直接雙擊 `Lunch-Run-v13.html` 即可遊玩，圖形引擎、地圖、封面、音樂與音效都在單檔內。中文語音使用瀏覽器與作業系統提供的語音，字幕可離線顯示。車庫右側可以選午餐城或台北，以及輕鬆、標準、高壓警備。停車後如果仍能前進、轉向或倒車，就有機會脫困。車庫中可以拖動模型旋轉，Shift 或右鍵拖曳可平移，Home 可讓模型歸位。3D 車庫預覽需要 WebGL 2。

## 製作與修改

把整份 ZIP 交給之後要繼續開發的人，從 `dist/` 中的原始碼開始。

| 功能 | 原始碼 |
|---|---|
| 車庫、設定、駕駛、HUD、道具 | `dist/index.html`、`dist/app.js`、`dist/vehicle.js` |
| 2D 動物角色、3D 車庫、十一款滑翔翼 | `dist/drivers.js`、`dist/zoo.js`、`dist/gallery.js`、`dist/glider.js` |
| 無限午餐城、商圈店面、預載街區與可打翻街具 | `dist/city.js`、`dist/storefronts.js`、`dist/street-props.js` |
| 台北路網、建物輪廓、捷運、景點 | `dist/taipei.js`、`dist/taipei-data.js` |
| 路人、燈池、2D 替代畫面 | `dist/pedestrians.js`、`dist/light.js`、`dist/pixel-renderer.js` |
| 警備強度、攔截與增援 | `dist/pursuit.js`、`dist/contacts.js` |
| 開場、警隊台詞、音樂音效 | `dist/story.js`、`dist/voice.js`、`dist/audio.js` |

使用 Node.js 24 和 Python 3，在專案根目錄執行以下指令。

```sh
node tests/physics.mjs
node tests/integrated.mjs
node tests/renderer.mjs
node tests/v9-capture.mjs
node tests/v9-driving.mjs
node tests/v10-streets.mjs
node tests/v11-markets.mjs
node tests/v12-strike.mjs
python3 build_html.py
```

打包會由 dist 重建根目錄的 `Lunch-Run-v13.html`。以原始碼開發時可執行 `python3 -m http.server 3000 --directory dist`。

## 台北實景資料

範圍約 9.1 × 6.3 公里，涵蓋萬華、大同、中正、大安、信義、松山等部分街區。由光復南路出發，可探索台北 101、國父紀念館、臺北市政府、松山文創園區、大安森林公園、台北小巨蛋、饒河街夜市、台北車站、西門紅樓與自由廣場。道路採真實地理座標轉換，水平座標約每單位一公尺。路寬、高程、建物、店面和捷運結構有遊戲化簡化。捷運站與出口為地面造景，可沿街尋找。

`dist/taipei-data.js` 中的 OpenStreetMap 資料取自 Geofabrik 2026-12-01 的臺灣資料，採 ODbL 1.0。要重新產生圖資，可下載 PBF 並安裝 Python 的 `osmium`，執行 `python3 scripts/extract-taipei.py taiwan-latest.osm.pbf`。HTML 內的圖資與 ZIP 提供的可編輯圖資相同。

- [© OpenStreetMap contributors 及圖資授權](https://www.openstreetmap.org/copyright)
- [Open Database License 1.0 全文](https://opendatacommons.org/licenses/odbl/1-0/)
- [Geofabrik 臺灣圖資](https://download.geofabrik.de/asia/taiwan.html)
- [台北捷運官方路線圖](https://english.metro.taipei/cp.aspx?n=1BE0AF76C79F9A38)

- [台北 101 官方建築故事](https://www.taipei-101.com.tw/en/corporate/story/content/b5eb46ce-8f1b-4f65-a0f4-11c3a54bb1ae)
- [國父紀念館建築與戶外空間](https://tcmb.culture.tw/zh-tw/detail?id=20190522000001&indexCode=BOCH_CountryCulture_11)

午餐城的一中風格商圈是遊戲原創街區。台北地圖的街道和主要建物位置沿用圖資，店面招牌和攤位是風格化造景。

- [臺中市觀光旅遊網 · 一中商圈](https://www.taichung.travel/zh-tw/Attractions/Intro/400/)

v13 加入五個街區、街邊招牌、區域活動、民車與機車，以及三星裝甲恐龍與戰鬥機。行人和駕駛的碰撞台詞依序播放。所有車型最大耐久調整為上一版的 65%，四捨五入至整數。
