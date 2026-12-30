---
title: "精密機械製造業｜ShareTech 防火牆汰換與 FortiGate 安全政策優化"
summary: "將既有 ShareTech 防火牆移轉至 FortiGate 91G，盤點舊有設定、轉換及優化 Firewall Policy，並以 UTM 訂閱權益與管理介面紀錄作為交付驗收佐證。"
description: "ShareTech 眾至防火牆升級 FortiGate 91G 的企業網路資安案例，涵蓋跨品牌設定搬移、Firewall Policy、虛擬伺服器與 UTM 授權驗收。"
category: "資訊安全"
categories: ["network", "security", "infra"]
tech: "ShareTech · FortiGate 91G · Firewall Policy · NAT · UTM"
weight: 40
draft: false
---

<div class="case-metrics">
<div><strong>ShareTech</strong><span>原有防火牆</span></div>
<div><strong>91G</strong><span>FortiGate 新設備</span></div>
<div><strong>UTM</strong><span>授權核對與交付驗收</span></div>
</div>

## 專案背景與目標

本案為精密機械製造業的防火牆汰換專案。原有 ShareTech（眾至）設備承載企業內外網路存取控制及既有對外服務；為提升資安防護與後續維運能力，改採 FortiGate 91G，並在設備切換過程中同步整理既有安全政策。

跨廠牌汰換的核心並非將設定原封不動複製，而是理解原有規則及服務關係，再以新平台對應的組態邏輯重新建置，兼顧業務服務延續、資安風險及日後管理效率。

## 我的參與與技術範圍

- 盤點原 ShareTech 防火牆的既有設定與安全規則。
- 參與跨廠牌組態移轉，將原有網路與 Policy 設定對應至 FortiGate 91G。
- 整理與優化 Firewall Policy，依業務用途及流量方向檢視存取需求。
- 製作驗收與交付文件，包含設備資訊、UTM 正式訂閱內容及授權狀態比對。

## 跨廠牌防火牆移轉

<div class="case-diagram" aria-label="防火牆移轉流程">
<div class="case-diagram-kicker">FIREWALL MIGRATION</div>
<div class="case-node case-node-muted"><b>ShareTech（眾至）防火牆</b><small>既有規則、物件與服務盤點</small></div>
<div class="case-line"></div>
<div class="case-node"><b>Configuration Migration · Policy Review</b><small>設定轉換、規則對應、服務存取檢查</small></div>
<div class="case-line"></div>
<div class="case-node case-node-highlight"><b>FortiGate 91G</b><small>新世代防火牆 · UTM 服務 · 驗收文件</small></div>
<div class="case-diagram-foot">遷移流程概念圖，非客戶實際網路拓樸。</div>
</div>

原 ShareTech 管理介面記錄涵蓋 LAN-to-WAN、WAN-to-LAN、WAN-to-DMZ、虛擬伺服器、端點 IP／MAC 清單及 Switch 管理資訊。這些項目在移轉前提供了原有環境的盤點依據。

![原 ShareTech 防火牆設定及 Policy 盤點](sharetech-policy.webp)

*既有設備實際組態畫面；管理資訊、公網及內部位址、物件名稱、MAC 和精確服務埠已遮蔽。點擊圖片可放大。*

| 設定盤點項目 | 移轉及檢視重點 |
|---|---|
| LAN → WAN | 內部使用者與設備對外存取、放行及拒絕規則 |
| WAN → LAN / DMZ | 對外服務允許範圍、來源與目的地、安全控管 |
| 虛擬伺服器 | 檢視既有 NAT／Port Forwarding 與 FortiGate VIP 的對應需求 |
| 網路與物件清單 | 核對來源／目的位址物件、IP、MAC 及群組 |
| 安全服務 | 依實際需求與正式 UTM 授權比對防護功能 |

以上為原系統盤點與新平台的對應方向；未公開完整規則、實際位址、連接埠或原始組態。

## Firewall Policy 優化

設定移轉也提供一次重新檢視既有安全政策的機會。舊設備中的規則包含多筆廣泛服務範圍及不同方向的存取控制，因此移轉時應以服務用途及實際業務需求為依據，而不是直接照抄所有歷史設定。

<div class="case-process">
<div><b>01　盤點既有規則</b><span>整理來源與目的地、流量方向、服務及允許／拒絕動作。</span></div>
<div><b>02　轉換設定</b><span>依 FortiGate 政策、位址及服務物件的組態結構重新對應。</span></div>
<div><b>03　政策優化</b><span>檢視規則順序、必要的服務範圍與權限合理性，避免把不必要的既有規則直接沿用。</span></div>
<div><b>04　切換與驗收</b><span>確認必要業務服務、檢視新設備政策及授權狀態，整理交付紀錄。</span></div>
</div>

![FortiGate 91G 防火牆汰換成果簡報及新平台政策管理畫面](feature.webp)

*專案簡報與實際 FortiGate Policy 畫面。簡報提及服務連續性目標；本公開案例未附完整測試紀錄，不以此聲稱量測為零中斷或特定政策減少比例。*

## UTM 授權核對與驗收

本案最初使用一個月的試用授權，之後切換至正式訂閱的 UTM License。驗收時，需確認 FortiGate 管理介面的授權狀態是否與正式合約的服務權益一致，而不是只查看所有圖示是否呈現綠色。

正式合約文件包含以下服務類別：

| 類別 | 正式合約列示內容 |
|---|---|
| 設備維護 | 硬體進階保固、韌體及一般更新、Premium 技術支援 |
| 網路威脅防護 | Advanced Malware Protection、FortiGuard IPS |
| 存取內容過濾 | URL、DNS 及影片過濾 |
| 郵件安全 | AntiSpam |
| 進階分析 | Attack Surface Security、AI-based Sandbox、DLP |
| 移轉支援 | FortiConverter Service 8x5 |

合約列示服務權益不等同所有功能皆已設定或啟用；實際套用範圍仍須依 Policy、安全設定、使用需求與測試結果確認。

### 試用授權與正式訂閱差異

由試用授權切換至正式訂閱後，部分未列入本案正式服務權益的項目會顯示到期。交付文件列舉 OT Security、SD-WAN Underlay、SD-WAN Overlay Controller、SD-WAN Orchestrator、IoT Detection 及 IPAM Cloud 等項目，並透過正式合約與授權狀態進行對照。

因此，當管理介面顯示 Expired，正確的驗收方式是先比對已購買的服務權益，確認是否為未續訂的試用功能，再逐項檢查屬於正式合約的必要服務。原始文件記載該時點的授權狀態，不代表今日的續約或運作狀態。

<details class="case-docs hv-gallery" open><summary>UTM 授權與交付驗收文件（5 頁）</summary>
<div class="hv-gallery-grid">
<figure><img src="utm-01.webp" alt="UTM 授權文件封面"><figcaption>01｜UTM 授權文件</figcaption></figure>
<figure><img src="utm-02.webp" alt="FortiGate 91G 設備資訊，序號及版本已遮蔽"><figcaption>02｜新防火牆設備資訊</figcaption></figure>
<figure><img src="utm-03.webp" alt="正式合約訂閱權益，註冊碼已遮蔽"><figcaption>03｜正式合約訂閱內容</figcaption></figure>
<figure><img src="utm-04.webp" alt="FortiGate 管理介面授權狀態"><figcaption>04｜FortiGate 管理介面授權檢視</figcaption></figure>
<figure><img src="utm-05.webp" alt="Product Entitlements 權益列表，日期已遮蔽"><figcaption>05｜產品權益清單與試用授權比對</figcaption></figure>
</div>
</details>

## 驗收與文件交付

本案公開的工程佐證包括舊設備設定盤點、新設備 Policy 管理畫面、設備型號、正式授權合約服務項目及管理介面授權狀態，供日後維運與核對使用。

完整的功能測試明細、逐項連線測試及客戶簽署驗收資料未於此公開版本呈現，故不將其列為已獨立確認的量測成果。

## 工程心得

防火牆汰換不是單純換上一台效能更好的設備，而是一次重新理解企業網路存取行為與安全邊界的機會。透過設定盤點、政策優化及交付文件，讓移轉後的環境更容易管理，也讓後續維運有清楚的核對依據。

*公開版保留技術流程及去識別化文件畫面，未公開客戶名稱、公網 IP、內部網路資訊、MAC、完整設備序號、訂單／合約註冊資訊、授權日期及原始設定檔。*
