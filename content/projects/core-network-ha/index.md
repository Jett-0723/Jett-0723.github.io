---
title: "製造業｜核心網路高可用性架構建置與 HA 異常排除"
summary: "從單台防火牆與核心交換器升級至雙設備備援，導入 FortiSwitch MCLAG、ICL Trunk 與 FortiGate HA；追查跨硬體世代的同步異常，並完成施工期間的服務復原。"
description: "FortiGate 91G Gen 1／Gen 2 硬體代差造成 HA Out-of-Sync 的實戰案例，包含 FortiSwitch 424E MCLAG、ICL、FortiLink、SPOF 與非授權 DHCP 排除。"
category: "企業網路"
categories: ["network", "security", "infra"]
tech: "FortiGate · FortiSwitch · HA · MCLAG · ICL"
weight: 30
draft: false
---

<div class="case-metrics">
<div><strong>2</strong><span>FortiGate 91G 主備規劃</span></div>
<div><strong>2</strong><span>FortiSwitch 核心交換器</span></div>
<div><strong>MCLAG</strong><span>雙核心互連已建立</span></div>
</div>

## 專案背景與目標

客戶原有網路架構僅配置單台防火牆與單台核心交換器。任一核心設備故障，都可能造成廠區網路服務中斷，形成單點故障（Single Point of Failure，SPOF）。

本案旨在提高核心網路基礎設施的可用性：增設防火牆與核心交換器，建立防火牆 Active-Passive HA 與核心交換器 MCLAG 架構，規劃冗餘鏈路，並降低設備或鏈路異常對既有服務的影響。

## 我的參與與技術範圍

- 參與核心網路高可用性架構規劃、設備與鏈路資源檢視。
- 參與 FortiGate HA 主備設定、FortiSwitch 納管與 MCLAG ICL Trunk 建置。
- 排查防火牆叢集選舉成功但組態未同步的問題，透過設定匯入交叉比對及硬體世代確認追查根因。
- 參與變更風險評估、施工記錄、服務復原及網路異常排除。

## 核心網路 HA 架構

<div class="case-diagram" aria-label="去識別化核心網路高可用性目標架構">
<div class="case-diagram-kicker">HIGH AVAILABILITY · TARGET ARCHITECTURE</div>
<div class="hv-sites">
<div class="hv-site"><b>Primary 路徑</b><div class="case-node case-node-primary"><b>FortiGate 91G</b><small>HA Primary · Active</small></div><div class="case-line"></div><div class="case-node"><b>Core Switch 01</b><small>FortiSwitch 424E 系列</small></div></div>
<div class="hv-site"><b>Secondary 路徑</b><div class="case-node case-node-primary"><b>FortiGate 91G</b><small>HA Secondary · Passive</small></div><div class="case-line"></div><div class="case-node"><b>Core Switch 02</b><small>FortiSwitch 424E 系列</small></div></div>
</div>
<div class="case-node case-node-highlight"><b>Heartbeat · FortiLink 冗餘 · MCLAG ICL Trunk</b><small>主備叢集通訊、核心互連與接入網路冗餘</small></div>
<div class="case-diagram-foot">目標架構的邏輯示意，非實體接線圖；防火牆主備完整同步與切換仍須驗證。</div>
</div>

| 層級 | 技術 | 設計目標 |
|---|---|---|
| 防火牆 | FortiGate 91G × 2、HA A-P | 一主一備，降低單台設備失效風險 |
| 核心交換器 | FortiSwitch 424E 系列 × 2、MCLAG | 透過雙核心提供多路徑鏈路冗餘 |
| 核心互連 | ICL Trunk（Inter-Chassis Link） | 提供對等交換器間的互連，支援 MCLAG 運作 |
| 管理與上行 | FortiLink、鏈路聚合 | 交換器集中管理與備援上行規劃 |

![原始架構異動簡報中的核心區域（局部截取）](feature.webp)

*實際規劃圖局部：防火牆主備、交叉上行與雙核心 MCLAG。此圖為設計目標，不代表完整 HA 已完成驗收。*

## 架構挑戰：10GbE 介面資源不足

FortiSwitch 424E 系列的 10G SFP+ 介面數量有限，原先規劃已占滿每台核心交換器的四個 10G 埠。在設計交叉連線、評估上行冗餘時發現，現有配置不足以同時保留原來所有 10G 鏈路及新增的第二條防火牆上行。

| 10G 介面用途 | 原規劃 | 交叉上行需求 |
|---|---:|---:|
| ICL 骨幹 | 2 | 2 |
| Server Farm 下行 | 1 | 1 |
| 防火牆上行 | 1 | 2 |
| 合計 | 4 | 5 |

因此需要重新評估 ICL 與下行鏈路的速率、頻寬需求及實體埠位配置，與供應端確認可行方案。特別是當單側上行發生故障時，須考慮經由 ICL 轉送流量可能產生的瓶頸，不能只追求線路數量而忽略剩餘容量。

![架構異動說明：10G SFP+ 介面資源與規劃限制](port-budget.webp)

*原始簡報節錄，已遮蔽精確埠號。*

## 核心交換器 MCLAG 建置

施工以逐步納管、確認連線狀態、建立 ICL Trunk、檢查 MCLAG 對等狀態為原則。兩台目標核心交換器成功被 FortiGate 納管，施工紀錄中的 MCLAG 診斷畫面也顯示 ICL 資訊、對等交換器與正常收送的 Keepalive 計數。

### CoreSW MCLAG 設定成功畫面

![MCLAG ICL 設定成功原始診斷截圖](mclag-cli.webp)

*ICL Trunk 已建立，Keepalive 封包正常收送；依原圖僅補遮完整設備序號及 MAC 位址。點擊圖片可放大查看。*

![FortiSwitch 管理畫面：兩台目標核心交換器已上線](switch-managed.webp)

*核心交換器由 FortiGate 納管。其他接入設備狀態非本次驗收重點。*

原先單台核心的設計風險，透過新增核心設備與冗餘架構規劃獲得改善方向；但仍需實際斷線與故障切換測試，才能驗證整體冗餘能力。

## 關鍵技術挑戰：FortiGate 91G HA 無法同步

### 問題現象

兩台設備皆為 FortiGate 91G。建立 HA 後，叢集已成功選出 Primary 與 Secondary，並取得心跳連線，但 Secondary 始終顯示 Out-of-Sync。這表示叢集通訊與主備選舉雖然已成立，卻不代表組態同步與備援功能完整。

### FW 未同步：實際 CLI 診斷

![FW 未同步狀況原始截圖](ha-cli.webp)

*使用者提供的原圖：主備選舉、Heartbeat 與組態同步狀態。由 in-sync / out-of-sync 可知角色已建立，但組態尚未完成同步。*

![FortiGate GUI：次要設備未同步](ha-gui.webp)

*GUI 顯示兩台設備的 HA 角色及次要設備未同步狀態。*

### 排查過程：從組態同步深入硬體相容性

<div class="case-process">
<div><b>01　確認叢集狀態</b><span>檢查主備選舉、Heartbeat 與 HA 同步狀態，確認問題並非單純無法建立心跳通訊。</span></div>
<div><b>02　組態匯入交叉測試</b><span>將原有主要防火牆的備份組態匯入新購設備，結果出現介面配置異常，顯示設備間存在介面映射差異。</span></div>
<div><b>03　追查硬體世代</b><span>後續與供應端確認，兩台雖同為 FortiGate 91G，卻分屬 Gen 1 與 Gen 2，設備供應世代不一致。</span></div>
<div><b>04　確認根因</b><span>原廠技術公告證實不同硬體世代的介面及板卡修訂不相容，混用不支援正常 HA 同步。</span></div>
</div>

### 同型號不代表相同硬體

根據 Fortinet 原廠針對 FortiGate 90G／91G 的技術公告，兩個硬體世代存在板卡版本與介面命名差異。相同型號並不代表可直接組成 HA 叢集。

| 項目 | Gen 1 | Gen 2 |
|---|---|---|
| 板卡 ID / Revision | 002 / Rev 1 | 003 / Rev 2 |
| 10GE 介面命名 | wan1、wan2 | x1、x2 |
| 預設 FortiLink 成員 | a、b | x1、x2 |
| HA 相容性 | 應配對相同世代 | 應配對相同世代 |

此案例中的異常是組態與介面的對應問題，而非實體網路介面被匯入設定檔後損壞。單純重新設定、重算 Checksum 或忽略硬體版本差異，並不能排除不同世代的相容性限制。

日後可在設備進場與變更前，透過以下唯讀診斷確認硬體和叢集資訊，並與採購規格交叉確認：

```text
get hardware status
show system interface
get system ha status
```

**原廠參考資料：** [Fortinet Technical Tip — FortiGate 90G/91G HA Out-of-Sync due to hardware generation incompatibility](https://community.fortinet.com/fortigate-3/troubleshooting-tip-ha-out-of-sync-in-fortigate-90g-and-91g-due-to-hardware-revision-generation-incompatibility-215989)。

設備世代不一致為本案已辨識的根因。後續需取得相同硬體世代的設備，重新建置並完成組態同步及切換驗證；目前提供的施工紀錄並未包含該次最終驗收，因此不將完整 HA 上線列為已完成成果。

## 變更管理與服務復原

發現 HA 異常無法在施工時段內排除後，依營運優先原則，暫停防火牆 HA 正式上線，回復既有可運作架構。服務復原後，有線網路已正常，但部分無線網路仍出現連線異常。

經封包檢視，發現終端收到的 IP 位址與預期 VLAN 的 DHCP 網段不符，進一步排查確認現場存在非授權 DHCP 回應來源。定位並隔離相關設備後，既有有線、無線網路與廠區服務恢復正常，並執行連線檢查。

<details class="case-docs hv-gallery" open><summary>完整施工事件紀錄（7 頁）</summary>
<div class="hv-gallery-grid">
<figure><img src="event-01.webp" alt="施工事件紀錄封面"><figcaption>01｜施工事件紀錄</figcaption></figure>
<figure><img src="construction-01.webp" alt="施工第一階段與進場紀錄"><figcaption>02｜HA 選舉、核心納管及異常排查</figcaption></figure>
<figure><img src="construction-02.webp" alt="施工第二階段與服務復原"><figcaption>03｜回復既有架構、DHCP 排除與連線驗證</figcaption></figure>
<figure><img src="ha-gui.webp" alt="防火牆未同步 GUI"><figcaption>04｜FW 未同步狀況（GUI）</figcaption></figure>
<figure><img src="ha-cli.webp" alt="防火牆未同步 CLI 原圖"><figcaption>05｜FW 未同步狀況（CLI 原圖）</figcaption></figure>
<figure><img src="switch-managed.webp" alt="CoreSW 被防火牆納管"><figcaption>06｜CoreSW 成功納管</figcaption></figure>
<figure><img src="mclag-cli.webp" alt="CoreSW MCLAG 設定成功圖"><figcaption>07｜CoreSW MCLAG 設定成功（原圖補遮序號、MAC）</figcaption></figure>
</div>
</details>

## 作業計畫與驗收準則

本案另有架構異動說明與作業計畫，涵蓋 ICL Trunk、Keepalive、腦裂（Split-Brain）風險、Checksum、效能與切換測試。以下按原簡報順序完整呈現 10 頁作業計畫；另提供完整 7 頁施工事件紀錄。為避免公開機密，客戶名稱及詳細接線埠位已遮蔽。原簡報中的「雙活」係架構規劃用語，防火牆實際採 HA A-P；頻寬與切換驗證為設計及測試目標，不代表最終已完成驗收。

<details class="case-docs hv-gallery" open><summary>完整專案說明與作業計畫簡報（10 頁）</summary>
<div class="hv-gallery-grid">
<figure><img src="plan-01.webp" alt="作業計畫封面"><figcaption>01｜作業計畫封面</figcaption></figure>
<figure><img src="plan-02.webp" alt="專案說明與前言"><figcaption>02｜專案說明：核心網路高可用性升級</figcaption></figure>
<figure><img src="plan-03.webp" alt="四階段作業計畫"><figcaption>03｜四階段作業計畫</figcaption></figure>
<figure><img src="plan-04.webp" alt="備援防火牆設定與風險管控"><figcaption>04｜備援防火牆設定與風險管控</figcaption></figure>
<figure><img src="plan-05.webp" alt="防火牆腦裂潛在風險"><figcaption>05｜防火牆 Split-Brain 潛在風險</figcaption></figure>
<figure><img src="plan-06.webp" alt="防火牆腦裂復原作法"><figcaption>06｜風險應對及服務復原 SOP</figcaption></figure>
<figure><img src="plan-07.webp" alt="核心交換器納管與連線"><figcaption>07｜核心交換器納管與連線</figcaption></figure>
<figure><img src="icl-plan.webp" alt="核心交換器備援骨幹"><figcaption>08｜核心交換器備援骨幹建置</figcaption></figure>
<figure><img src="verification-plan.webp" alt="MCLAG 驗證與壓力測試"><figcaption>09｜MCLAG 驗證與壓力測試計畫</figcaption></figure>
<figure><img src="plan-10.webp" alt="去識別化接線資訊與鏈路功能"><figcaption>10｜鏈路功能與接線規劃（精確埠位已遮蔽）</figcaption></figure>
</div>
</details>

| 驗證項目 | 本次施工狀態 |
|---|---|
| 新核心設備納管 | 已完成 |
| MCLAG ICL 建立與心跳收送 | 已確認 |
| 防火牆 HA 主備選舉 | 已建立角色 |
| 防火牆 HA 組態同步 | 未完成，已辨識硬體世代不相容 |
| 既有網路服務復原 | 已完成 |
| 完整 HA 故障切換驗收 | 待相同世代設備與後續測試確認 |

## 工程心得

高可用性並不是把設備數量乘以二，而是讓架構在故障發生後，仍能有可預期的行為。本案讓我理解，採購與相容性驗證本身就是架構設計的一部分：即使產品型號相同，也要確認硬體 Revision、介面映射、韌體及供應規格；而真正的高可用性，也必須以成功同步、故障切換及實際服務測試來驗證。

遇到異常時，保留可回復路徑、優先恢復客戶營運，再依證據逐步收斂問題，是企業核心網路變更不可缺少的工程紀律。

*公開版本僅保留技術要點及去識別化施工資料；原始 PDF、完整網路拓樸、未遮蔽完整接線表、完整設備序號、MAC、管理位址及組態檔不公開。*
