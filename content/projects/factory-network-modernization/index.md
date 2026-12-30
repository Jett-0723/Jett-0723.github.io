---
title: "化妝品製造廠｜全廠網路核心汰換與無線網路建置"
summary: "從全廠核心交換器移轉、工業環境 RF 規劃到 48 顆 Aruba AP 集中管理，記錄現場建置與跨廠牌網路問題排除。"
description: "化妝品製造廠全廠網路升級案例：Cisco Catalyst 9300X 核心汰換、Aruba 無線網路、現地場勘、HA 異常排查與控制器容量問題。"
category: "企業網路"
categories: ["network", "infra"]
tech: "Cisco · Aruba · 10GbE · LACP · WLAN"
weight: 10
draft: false
---

<div class="case-metrics">
<div><strong>48</strong><span>Aruba AP-505 導入數量</span></div>
<div><strong>10G</strong><span>規劃光纖網路骨幹</span></div>
<div><strong>9012</strong><span>Aruba 集中式控制器</span></div>
</div>

## 專案背景與目標

本案為化妝品製造廠的全廠區網路升級專案，包含核心交換器汰換、既有網路整合，以及新建 Aruba 無線網路。與一般辦公環境相比，製造廠區同時存在產線設備、庫板隔間、天車與高架管線，網路變更與施工都必須考量實際生產環境。

核心設備的更換會影響全廠網路，因此除了設備導入，也要處理既有網路的互通性、備援架構及移轉後的穩定性。

## 我的職責

- 繪製全廠網路架構圖，梳理核心層、既有交換設備、無線控制器與接入層的關聯。
- 參與無線涵蓋規劃與現地場勘，依據實際環境評估 AP 佈放及施工位置。
- 參與核心交換器汰換、無線設備導入，以及建置期間的網路異常分析與排除。

## 網路架構與設備整合

原有核心交換器為 HPE 5130，升級後以 Cisco Catalyst 9300X 作為網路核心，並與既有網路設備及新增的 Aruba 無線架構整合。規劃以 10GbE 光纖骨幹及 LACP 連線聚合串接廠區接入網路，透過 PoE 交換設備為無線 AP 提供網路與電力。

<div class="case-diagram" aria-label="去識別化網路架構概念圖">
<div class="case-diagram-kicker">NETWORK ARCHITECTURE</div>
<div class="case-node case-node-muted"><b>既有防火牆 HA</b><small>網路邊界與備援</small></div>
<div class="case-line"></div>
<div class="case-node case-node-primary"><b>Cisco Catalyst 9300X</b><small>新核心交換器</small></div>
<div class="case-line"></div>
<div class="case-diagram-branches">
<div class="case-branch"><div class="case-node"><b>既有接入網路</b><small>保留既有服務</small></div></div>
<div class="case-branch"><div class="case-node"><b>Aruba 1930 PoE</b><small>10GbE / LACP 骨幹</small></div><div class="case-line"></div><div class="case-node case-node-highlight"><b>48 × AP-505</b><small>產線・辦公・倉儲</small></div></div>
<div class="case-branch"><div class="case-node"><b>Aruba 9012</b><small>集中式無線管理</small></div></div>
</div>
<div class="case-diagram-foot">邏輯架構示意，非實體接線圖；省略客戶識別資訊、精確連接細節及設備位址。</div>
</div>

| 設備或技術 | 專案用途 |
|---|---|
| Cisco Catalyst 9300X | 新核心交換器 |
| HPE 5130 | 原核心設備、既有架構整合 |
| Aruba 1930 PoE | 無線接入層與 AP 供電 |
| Aruba AP-505 × 48 | 全廠無線網路 |
| Aruba 9012 | AP 集中管理 |
| 10GbE / LACP | 骨幹連線與鏈路聚合規劃 |

![本人繪製的網路架構圖（客戶名稱已去識別化）](architecture-redacted.png)

*實際規劃架構圖，保留設備及鏈路類型，移除客戶名稱。*

## 工業環境的無線覆蓋規劃

在設計階段，先透過無線訊號熱感圖（RF Heatmap）規劃 AP 的候選位置及訊號涵蓋範圍。但熱感圖是規劃工具，不代表實際施工可以完全按照理想點位執行。

本案產線分布有庫板隔間、天車、大型機台及高架管線等限制。這些障礙會影響無線訊號傳播，也可能限制 AP 的安裝高度與位置。因此必須搭配現地場勘，評估施工可行性、走線條件及實際涵蓋需求，再調整點位。

<div class="case-process">
<div><b>01　熱感圖規劃</b><span>依平面配置推估候選 AP 點位與涵蓋範圍。</span></div>
<div><b>02　現地場勘</b><span>確認庫板、天車、機台、走線及可施工位置。</span></div>
<div><b>03　調整與建置</b><span>在現場限制與無線覆蓋需求間取得平衡。</span></div>
<div><b>04　驗證</b><span>以實際連線與 AP 上線狀態檢視建置結果；涵蓋率仍以現場量測為準。</span></div>
</div>

熱感圖的意義是協助工程規劃與找出可能的訊號弱區，而不是保證實際覆蓋率。此處僅呈現規劃圖的局部區域，不公開客戶廠房完整配置。

![RF 熱感圖局部（規劃值，非完工實測）](rf-plan-detail.jpg)

*原圖色階：紅色 −45、橘色 −55、綠色 −65（原圖標示 dB）。此圖為規劃資料，不是完工覆蓋率量測結果。*

## 施工與現地實務

![本案無線 AP、機箱與高架線路施工紀錄](feature.webp)

*實際施工紀錄：因應廠區高度與機械設備限制，配合高架作業、機箱及線路施工，選擇可行的無線設備安裝位置。*

## 工程文件與設定紀錄

現場施工之外，設備清冊與設定盤點也是移轉時的重要依據。以下節錄原設備清單及 HPE 5130 的設定類型，對管理位址、MAC、VLAN 編號、原始設備名稱與位置進行完全遮蔽。

| 清冊內容 | 實際記錄 |
|---|---|
| 無線 AP | Aruba AP-505 × 48 |
| 無線控制器 | Aruba 9012 |
| 管理 IP、MAC、設備名稱及位置 | 已遮蔽 |

<details class="case-docs"><summary>展開 48 顆 AP 的去識別化清單</summary>
<div class="case-doc-table"><table><thead><tr><th>公開代號</th><th>設備型號</th><th>管理 IP / MAC / 位置</th></tr></thead><tbody>
<tr><td>AP-01</td><td>Aruba AP-505</td><td>●●●● / ●●●● / 已遮蔽</td></tr>
<tr><td>AP-02</td><td>Aruba AP-505</td><td>●●●● / ●●●● / 已遮蔽</td></tr>
<tr><td>AP-03</td><td>Aruba AP-505</td><td>●●●● / ●●●● / 已遮蔽</td></tr>
<tr><td>AP-04</td><td>Aruba AP-505</td><td>●●●● / ●●●● / 已遮蔽</td></tr>
<tr><td>AP-05</td><td>Aruba AP-505</td><td>●●●● / ●●●● / 已遮蔽</td></tr>
<tr><td>AP-06</td><td>Aruba AP-505</td><td>●●●● / ●●●● / 已遮蔽</td></tr>
<tr><td>AP-07</td><td>Aruba AP-505</td><td>●●●● / ●●●● / 已遮蔽</td></tr>
<tr><td>AP-08</td><td>Aruba AP-505</td><td>●●●● / ●●●● / 已遮蔽</td></tr>
<tr><td>AP-09</td><td>Aruba AP-505</td><td>●●●● / ●●●● / 已遮蔽</td></tr>
<tr><td>AP-10</td><td>Aruba AP-505</td><td>●●●● / ●●●● / 已遮蔽</td></tr>
<tr><td>AP-11</td><td>Aruba AP-505</td><td>●●●● / ●●●● / 已遮蔽</td></tr>
<tr><td>AP-12</td><td>Aruba AP-505</td><td>●●●● / ●●●● / 已遮蔽</td></tr>
<tr><td>AP-13</td><td>Aruba AP-505</td><td>●●●● / ●●●● / 已遮蔽</td></tr>
<tr><td>AP-14</td><td>Aruba AP-505</td><td>●●●● / ●●●● / 已遮蔽</td></tr>
<tr><td>AP-15</td><td>Aruba AP-505</td><td>●●●● / ●●●● / 已遮蔽</td></tr>
<tr><td>AP-16</td><td>Aruba AP-505</td><td>●●●● / ●●●● / 已遮蔽</td></tr>
<tr><td>AP-17</td><td>Aruba AP-505</td><td>●●●● / ●●●● / 已遮蔽</td></tr>
<tr><td>AP-18</td><td>Aruba AP-505</td><td>●●●● / ●●●● / 已遮蔽</td></tr>
<tr><td>AP-19</td><td>Aruba AP-505</td><td>●●●● / ●●●● / 已遮蔽</td></tr>
<tr><td>AP-20</td><td>Aruba AP-505</td><td>●●●● / ●●●● / 已遮蔽</td></tr>
<tr><td>AP-21</td><td>Aruba AP-505</td><td>●●●● / ●●●● / 已遮蔽</td></tr>
<tr><td>AP-22</td><td>Aruba AP-505</td><td>●●●● / ●●●● / 已遮蔽</td></tr>
<tr><td>AP-23</td><td>Aruba AP-505</td><td>●●●● / ●●●● / 已遮蔽</td></tr>
<tr><td>AP-24</td><td>Aruba AP-505</td><td>●●●● / ●●●● / 已遮蔽</td></tr>
<tr><td>AP-25</td><td>Aruba AP-505</td><td>●●●● / ●●●● / 已遮蔽</td></tr>
<tr><td>AP-26</td><td>Aruba AP-505</td><td>●●●● / ●●●● / 已遮蔽</td></tr>
<tr><td>AP-27</td><td>Aruba AP-505</td><td>●●●● / ●●●● / 已遮蔽</td></tr>
<tr><td>AP-28</td><td>Aruba AP-505</td><td>●●●● / ●●●● / 已遮蔽</td></tr>
<tr><td>AP-29</td><td>Aruba AP-505</td><td>●●●● / ●●●● / 已遮蔽</td></tr>
<tr><td>AP-30</td><td>Aruba AP-505</td><td>●●●● / ●●●● / 已遮蔽</td></tr>
<tr><td>AP-31</td><td>Aruba AP-505</td><td>●●●● / ●●●● / 已遮蔽</td></tr>
<tr><td>AP-32</td><td>Aruba AP-505</td><td>●●●● / ●●●● / 已遮蔽</td></tr>
<tr><td>AP-33</td><td>Aruba AP-505</td><td>●●●● / ●●●● / 已遮蔽</td></tr>
<tr><td>AP-34</td><td>Aruba AP-505</td><td>●●●● / ●●●● / 已遮蔽</td></tr>
<tr><td>AP-35</td><td>Aruba AP-505</td><td>●●●● / ●●●● / 已遮蔽</td></tr>
<tr><td>AP-36</td><td>Aruba AP-505</td><td>●●●● / ●●●● / 已遮蔽</td></tr>
<tr><td>AP-37</td><td>Aruba AP-505</td><td>●●●● / ●●●● / 已遮蔽</td></tr>
<tr><td>AP-38</td><td>Aruba AP-505</td><td>●●●● / ●●●● / 已遮蔽</td></tr>
<tr><td>AP-39</td><td>Aruba AP-505</td><td>●●●● / ●●●● / 已遮蔽</td></tr>
<tr><td>AP-40</td><td>Aruba AP-505</td><td>●●●● / ●●●● / 已遮蔽</td></tr>
<tr><td>AP-41</td><td>Aruba AP-505</td><td>●●●● / ●●●● / 已遮蔽</td></tr>
<tr><td>AP-42</td><td>Aruba AP-505</td><td>●●●● / ●●●● / 已遮蔽</td></tr>
<tr><td>AP-43</td><td>Aruba AP-505</td><td>●●●● / ●●●● / 已遮蔽</td></tr>
<tr><td>AP-44</td><td>Aruba AP-505</td><td>●●●● / ●●●● / 已遮蔽</td></tr>
<tr><td>AP-45</td><td>Aruba AP-505</td><td>●●●● / ●●●● / 已遮蔽</td></tr>
<tr><td>AP-46</td><td>Aruba AP-505</td><td>●●●● / ●●●● / 已遮蔽</td></tr>
<tr><td>AP-47</td><td>Aruba AP-505</td><td>●●●● / ●●●● / 已遮蔽</td></tr>
<tr><td>AP-48</td><td>Aruba AP-505</td><td>●●●● / ●●●● / 已遮蔽</td></tr>
</tbody></table></div><p>公開代號為重新編排，非原有設備名稱。</p></details>

HPE 5130 設定盤點中可見動態鏈路聚合與 Trunk VLAN 設定。以下僅列出實際存在的指令類型，非連續完整設定，不可直接套用：

```text
link-aggregation mode dynamic
port link-type trunk
port trunk permit vlan [已遮蔽]
```

不公開原始設定中的管理帳號、認證資訊、網路位址及其他內部參數。

## 技術挑戰：核心交換器汰換後間歇性掉封包

### 問題現象

核心交換器汰換完成後，網路初期約五分鐘運作正常，但持續運行一段時間後開始出現間歇性封包遺失。短時間的連通測試並不足以反映整體網路的穩定性。

### 根因與處理過程

依原始專案處理紀錄，異常根因為既有防火牆 HA 心跳線故障，造成雙機誤判對方離線、同時爭奪主控權，形成 Split-brain（腦裂）狀態，使對外網路發生間歇性中斷。

- **暫時恢復服務：** 異常發生時，先隔離其中一台防火牆的對外連線，使網路恢復。
- **縮小排查範圍：** 確認 HA 參數設定正常後，將排查重點轉向實體層與心跳線。
- **根因修復：** 更換異常心跳線後，HA 恢復正常，對外網路也恢復穩定。
- **修復後驗證：** 透過連續 Ping 與網路測速觀察修復後的連線狀態。

此案例提醒我，核心移轉後發生的異常不一定源自新交換器。除了檢查 LACP 與交換器狀態，也必須一併驗證 HA 角色、心跳連線及長時間的服務連通性。

### 延伸問題：既有 Zyxel 交換器管理模式

既有 Zyxel GS1920 原本處於 NCC 雲端管理模式，恢復原廠設定後仍會自動回到雲端管理。依本案紀錄，在本地管理模式中關閉 NCC 功能後，設備便能維持本地管理，避免切換回雲端時覆蓋既有設定。

## 技術挑戰：48 顆 AP 為何只能上線 32 顆？

### 問題現象

本案導入 48 顆 Aruba AP-505，使用 Aruba 9012 作為無線控制器。但是初期控制器只能納管 32 顆 AP，其餘 16 顆始終無法完成上線。

### 根因與解決方式

經確認 Aruba 原廠版本資訊，9012 的 AP 納管上限與 ArubaOS 韌體版本有關。原廠 **ArubaOS 8.12.0.0 Release Notes** 說明，該版本將 9012 控制器可管理的最大 AP 數量從 32 提高至 64。

<div class="case-capacity" aria-label="控制器 AP 容量與本案部署結果">
<div class="case-capacity-row"><div><b>升級前</b><span>32 / 48 顆</span></div><div class="case-track"><span style="width:50%"></span></div></div>
<div class="case-capacity-row"><div><b>升級後實際納管</b><span>48 顆</span></div><div class="case-track"><span class="case-bar-success" style="width:75%"></span></div></div>
<div class="case-capacity-row"><div><b>原廠新版容量上限</b><span>64 顆</span></div><div class="case-track"><span class="case-bar-limit" style="width:100%"></span></div></div>
<div class="case-diagram-foot">共同尺度：0–64 AP。48 顆為本案實際部署數量，64 顆為原廠所述容量上限。</div>
</div>

透過升級控制器韌體，原先未能加入的 16 顆 AP 完成納管，最終控制器顯示 48 顆 AP 上線。此案例也提醒我：設備規格、授權數量及實際韌體版本的支援能力，必須在規劃階段一併確認。

![Aruba 9012 控制器儀表板，顯示 48 顆 AP 上線](aruba-ap-dashboard.webp)

*實際控制器驗證畫面：升級韌體後，Dashboard 顯示 48 顆 AP 上線，並呈現當下的用戶端連線及無線電頻道品質狀態。此為單一時間點的畫面。*

參考資料：[HPE Aruba Networking — ArubaOS 8.12.0.0 Release Notes（第 9 頁，9012 控制器 AP 容量變更）](https://www.arubanetworks.com/techdocs/ArubaOS-8.x-Books/Release-Notes/812/ArubaOS-8.12.0.0-Release-Notes.pdf#page=9)。

## 原始專案簡報節錄

以下選錄實際專案簡報的五張畫面，保留原有版面與處理紀錄，並移除廠區名稱、測速識別資訊及本機帳號路徑。點擊圖片可開啟高清版本。

<figure>
<img src="presentation-overview.jpg" alt="原始專案簡述：Cisco 9300X、Aruba 1930 PoE 與 AP-505 設備導入">
<figcaption>專案簡述｜核心、邊緣交換器及無線設備導入範圍。</figcaption>
</figure>

<figure>
<img src="presentation-root-cause.jpg" alt="原始問題分析：防火牆 HA 腦裂及 Zyxel GS1920 NCC 雲端管理模式">
<figcaption>問題與原因｜HA 心跳線故障與既有交換器雲端管理模式。</figcaption>
</figure>

<figure>
<img src="presentation-migration.jpg" alt="原始汰換紀錄：核心汰換、既有防火牆 WAN 線路保留及 HA 異常排除">
<figcaption>處理流程｜核心交換器切換、既有設備整合與異常應變。</figcaption>
</figure>

<figure>
<img src="presentation-ha-resolution.jpg" alt="原始 HA 修復紀錄：檢查雙機設定、排查實體層並更換心跳線">
<figcaption>根因修復｜確認 HA 設定後轉向實體層排查，並更換心跳線。</figcaption>
</figure>

<figure>
<img src="presentation-validation.jpg" alt="修復後網路驗證：連續 Ping 與網路測速紀錄">
<figcaption>修復後驗證｜原始簡報中的 Ping 與測速結果，僅代表當時測試紀錄，非長期 SLA 保證。</figcaption>
</figure>

## 專案成果與反思

- 完成全廠核心交換器汰換及既有網路整合的實務建置。
- 透過熱感圖與現地場勘，將無線規劃落實至具備施工條件的點位。
- 完成 48 顆 Aruba AP 的集中式納管，排除韌體版本造成的 32 顆容量限制。
- 累積跨廠牌核心交換器、防火牆 HA 與無線控制器的問題排除經驗。

這次的經驗讓我更重視「設計、實際施工、移轉測試與版本驗證」之間的關聯。良好的網路架構不只存在於規劃圖上，也必須能在現場限制下運作，並在變更後持續驗證其穩定性。

*為保護客戶環境，本案例只呈現技術摘要、簡化架構及經選擇的施工紀錄；完整內部文件、原始簡報檔及平面圖未公開，清冊、設定及簡報僅展示經選擇與遮蔽的摘要或節錄。*
