---
title: "化妝品製造業｜雙站點 Hyper-V 三層式虛擬化叢集建置"
summary: "兩座獨立 Hyper-V Failover Cluster、四台 HPE DL380、雙路 iSCSI 共用儲存，從 AD、叢集網路及高可用性驗證，到完整驗收與維運交接。"
description: "企業三層式虛擬化架構實務：Hyper-V Failover Cluster、HPE MSA 2070、Alletra 5010、AD DS、CSV、Quorum、iSCSI 與 Live Migration。"
category: "系統與儲存"
categories: ["infra"]
tech: "Hyper-V · AD DS · HPE SAN · iSCSI · HA"
weight: 20
draft: false
---

<div class="case-metrics">
<div><strong>2</strong><span>獨立 Hyper-V 叢集</span></div>
<div><strong>4</strong><span>HPE DL380 運算節點</span></div>
<div><strong>2</strong><span>企業級共用儲存平台</span></div>
</div>

## 專案背景與目標

延續化妝品製造業的 IT 基礎架構升級，本案聚焦於虛擬化與儲存整合。隨著虛擬機數量及資料量成長，既有分散式伺服器與儲存環境逐漸面臨維護、容量擴充與服務可用性等挑戰。

本次導入傳統三層式架構（Three-tier Architecture），將運算、網路與儲存分層，於總部與廠區各自建立一座雙節點 Microsoft Hyper-V Failover Cluster，以集中管理 VM 並支援節點間移轉與故障切換。兩座叢集各自運作，並非跨站點伸展叢集。

## 我的職責

- 參與三層式架構規劃與設備選型，整理運算、網路及儲存之間的相依關係。
- 建置 AD DS、主機加入網域及時間同步，完成 Hyper-V、Failover Clustering 與叢集角色設定。
- 建置 iSCSI 共用儲存連線、CSV、磁碟見證及叢集網路分流。
- 執行叢集驗證、VM 移轉與可用性測試，檢查儲存系統運作狀態。
- 製作架構比較、驗收報告、操作教學及維運交接文件。

## 三層式架構與雙站點規劃

<div class="case-diagram hv-architecture" aria-label="兩獨立站點三層式虛擬化概念架構">
<div class="case-diagram-kicker">THREE-TIER VIRTUALIZATION</div>
<div class="hv-sites">
<div class="hv-site"><b>總部叢集</b><div class="case-node case-node-primary"><b>2 × HPE DL380</b><small>Hyper-V Failover Cluster · 運算層</small></div><div class="case-line"></div><div class="case-node"><b>iSCSI / Ethernet</b><small>儲存、遷移、管理 · 網路層</small></div><div class="case-line"></div><div class="case-node case-node-highlight"><b>HPE MSA 2070</b><small>共用 LUN / CSV / Witness · 儲存層</small></div></div>
<div class="hv-site"><b>廠區叢集</b><div class="case-node case-node-primary"><b>2 × HPE DL380</b><small>Hyper-V Failover Cluster · 運算層</small></div><div class="case-line"></div><div class="case-node"><b>iSCSI / Ethernet</b><small>儲存、遷移、管理 · 網路層</small></div><div class="case-line"></div><div class="case-node case-node-highlight"><b>HPE Alletra 5010</b><small>共用 LUN / CSV / Witness · 儲存層</small></div></div>
</div>
<div class="case-diagram-foot">去識別化邏輯示意；兩座叢集獨立運作，省略實體接線、位址與客戶資訊。</div>
</div>

| 架構層級 | 設備及技術 | 用途 |
|---|---|---|
| Compute 運算層 | HPE DL380 × 4、Hyper-V | 各站點兩節點，承載高可用性虛擬機 |
| Network 網路層 | iSCSI 1/2、LM、Heartbeat、MGMT | 儲存傳輸、叢集通訊、遷移及管理分流 |
| Storage 儲存層 | HPE MSA 2070、HPE Alletra 5010 | 每站點提供共用儲存與磁碟見證 |
| 基礎服務 | Active Directory Domain Services | 網域身分、主機與叢集管理基礎 |

在前期方案比較中，也納入 Synology SA3410 作為端點備份儲存的選項，以及 Alletra 5010 作為 VM 主儲存的架構。此比較屬規劃階段的方案與產品定位，非本案實測 IOPS；端點備份方案不列為已完成的叢集驗收成果。

## AD 與 Failover Cluster 建置

AD DS 建置完成後，將 Hyper-V 主機加入網域並確認時間同步。完成 Hyper-V 與 Failover Clustering 功能安裝、節點相容性檢查及 Cluster Validate Configuration，再建立叢集、設定核心資源並將需要高可用性的 VM 加入叢集角色。

高可用性不只是兩台主機，而是由節點、共用儲存、仲裁、叢集通訊及 VM 角色共同構成。驗收文件記載兩座叢集節點皆正常加入，叢集驗證無 Error（Warning 需另行確認）。

![廠區 Failover Cluster 節點狀態：兩台 Hyper-V 節點已加入](site-b-12.webp)

## 共用儲存與叢集仲裁

透過 iSCSI 將外部 SAN 的共用 LUN 提供給 Hyper-V 節點，並於 Failover Cluster Manager 中確認磁碟狀態。

- **CSV（Cluster Shared Volume）：** 供高可用性 VM 的組態與虛擬磁碟使用，使節點間可共用 VM 儲存。
- **Disk Witness（磁碟見證）：** 以獨立的小型 LUN 作為仲裁見證，協助雙節點叢集決定是否維持仲裁。
- **iSCSI 1 / iSCSI 2：** 將儲存連線與管理、VM 流量區隔，保留獨立儲存路徑供設計與驗證。

![廠區儲存驗收：獨立的磁碟見證與 CSV（10 GB、24 TB）](site-b-13.webp)

總部與廠區的磁碟容量不同；總部原始驗收簡報的說明文字與畫面容量不一致，此處以功能用途為主，未將說明文字中的容量當作已驗證數值。

## 叢集網路分流

本案依不同流量目的設定專用網路，降低管理、儲存與 VM 遷移流量互相影響。

| 網路 | 叢集用途 | 設計目的 |
|---|---|---|
| iSCSI 1 | 不供叢集通訊 | 第一條 SAN 儲存連線 |
| iSCSI 2 | 不供叢集通訊 | 第二條 SAN 儲存連線 |
| LM1 & HeartBeat | 僅叢集 | Live Migration 與節點心跳 |
| LM2 & HeartBeat | 僅叢集 | 第二路遷移與叢集通訊 |
| MGMT | 叢集與用戶端 | 節點管理與叢集管理存取 |

![廠區叢集五組網路與用途設定（實際驗收畫面）](site-b-14.webp)

廠區的驗收畫面顯示五組網路；總部驗收截圖則顯示四組，其中 Live Migration 與 Heartbeat 使用同一組網路名稱。本文保留兩站點實際紀錄的差異，不將五組配置套用至所有站點。

## VM 移轉、故障切換與驗收

驗收涵蓋節點與儲存健康狀態、叢集網路角色、VM 高可用性及節點移轉。測試期間持續觀察 Ping、VM 角色與服務存取，並在移轉完成後確認 VM 的擁有者節點及運作狀態。

<div class="case-process">
<div><b>建置驗證</b><span>確認節點、儲存、叢集角色及網路狀態。</span></div>
<div><b>Live Migration</b><span>在來源主機仍可運作時，執行 VM 遷移並觀察服務連通性。</span></div>
<div><b>停機情境</b><span>依驗收紀錄進行主機停機情境測試，檢視角色轉移與服務恢復。</span></div>
<div><b>完成驗收</b><span>確認擁有者節點、VM 狀態及服務可存取性。</span></div>
</div>

![移轉期間叢集角色與即時移轉進度](site-b-17.webp)

![移轉完成後，VM 角色與擁有者節點驗證](site-b-20.webp)

**Live Migration 與故障切換的差異：** 正常主機間遷移可在 VM 運作時執行；若主機突然失效，Failover Cluster 可能需在存活節點重新啟動 VM，存在服務中斷時間。原始驗收文件中的停機情境與即時移轉敘述需依此區分，不能將本次受控測試視為所有故障均零停機的保證。

## 儲存健康度與現場問題處理

在總部 MSA 2070 建置與驗收期間，亦針對機房設備的高風扇轉速及運作聲響進行檢查。依原始紀錄，機房溫度由約 30°C 調整至 22°C 後，觀察到風扇轉速從約 13,680 RPM 降至 10,200 RPM，現場運作聲響亦有改善。

![MSA 2070 風扇轉速前後比較](site-a-09.webp)

此外整理了 Storage Management Utility、磁碟群組抹除進度、風扇、硬碟溫度與機箱感測器的多輪檢測紀錄，作為與原廠溝通及驗收佐證。上述數值為當次觀察紀錄，並非通用的設備效能或溫度基準。

## 文件產出與維運交接

除了將系統建置完成，我也將驗收項目與操作知識整理成文件，協助後續維運人員辨識叢集核心資源、節點、角色、儲存、網路及日常 VM 操作。

教學內容涵蓋高可用性 VM 建立、CSV 放置位置、虛擬硬體世代、記憶體、VHDX、ISO 安裝、資源調配、Live Migration 與 Quick Migration 的使用情境。這讓後續維運不必只依賴工程師的口頭交接，也有可查閱的操作依據。

## 專案文件與實際畫面

以下是經去識別化處理的原始專案技術頁面。可展開各類別並點開圖片查看原尺寸；不公開原始簡報檔、客戶名稱、實際管理位址、網域、主機識別資訊及設備唯一識別碼。

<details class="case-docs hv-gallery"><summary>架構規劃與方案比較（6 張）</summary>
<div class="hv-gallery-grid">
<figure><img src="feature.webp" alt="三層式架構與端點備份方案示意"><figcaption>三層式架構與端點備份方案示意</figcaption></figure>
<figure><img src="design-03.webp" alt="主儲存與備份儲存的方案定位"><figcaption>主儲存與備份儲存的方案定位</figcaption></figure>
<figure><img src="design-04.webp" alt="Hyper-V 雙節點架構規劃（高可用性不等於所有故障零停機）"><figcaption>Hyper-V 雙節點架構規劃（高可用性不等於所有故障零停機）</figcaption></figure>
<figure><img src="design-05.webp" alt="Alletra 5010 方案優勢"><figcaption>Alletra 5010 方案優勢</figcaption></figure>
<figure><img src="design-06.webp" alt="架構優勢總結"><figcaption>架構優勢總結</figcaption></figure>
<figure><img src="design-07.webp" alt="產品方案比較（原規劃資料，非實測效能）"><figcaption>產品方案比較（原規劃資料，非實測效能）</figcaption></figure>
</div>
</details>

<details class="case-docs hv-gallery"><summary>總部叢集・HPE MSA 2070 驗收紀錄（20 張）</summary>
<div class="hv-gallery-grid">
<figure><img src="site-a-03.webp" alt="專案背景與設備拓撲"><figcaption>專案背景與設備拓撲</figcaption></figure>
<figure><img src="site-a-04.webp" alt="專案目標"><figcaption>專案目標</figcaption></figure>
<figure><img src="site-a-05.webp" alt="系統架構概述"><figcaption>系統架構概述</figcaption></figure>
<figure><img src="site-a-06.webp" alt="驗收項目總覽"><figcaption>驗收項目總覽</figcaption></figure>
<figure><img src="site-a-07.webp" alt="環境與硬體確認"><figcaption>環境與硬體確認</figcaption></figure>
<figure><img src="site-a-08.webp" alt="AD 網域與主機狀態"><figcaption>AD 網域與主機狀態</figcaption></figure>
<figure><img src="site-a-09.webp" alt="機房溫度及風扇轉速改善"><figcaption>機房溫度及風扇轉速改善</figcaption></figure>
<figure><img src="site-a-10.webp" alt="儲存健康狀態"><figcaption>儲存健康狀態</figcaption></figure>
<figure><img src="site-a-11.webp" alt="集區與磁碟群組狀態"><figcaption>集區與磁碟群組狀態</figcaption></figure>
<figure><img src="site-a-12.webp" alt="硬碟溫度"><figcaption>硬碟溫度</figcaption></figure>
<figure><img src="site-a-13.webp" alt="機箱感測器狀態"><figcaption>機箱感測器狀態</figcaption></figure>
<figure><img src="site-a-14.webp" alt="兩節點加入 Failover Cluster"><figcaption>兩節點加入 Failover Cluster</figcaption></figure>
<figure><img src="site-a-15.webp" alt="共用儲存與仲裁（容量以畫面為準）"><figcaption>共用儲存與仲裁（容量以畫面為準）</figcaption></figure>
<figure><img src="site-a-16.webp" alt="叢集網路（畫面實際為四組）"><figcaption>叢集網路（畫面實際為四組）</figcaption></figure>
<figure><img src="site-a-17.webp" alt="VM 移轉測試方法"><figcaption>VM 移轉測試方法</figcaption></figure>
<figure><img src="site-a-18.webp" alt="主機停機情境"><figcaption>主機停機情境</figcaption></figure>
<figure><img src="site-a-19.webp" alt="VM 角色移轉進度"><figcaption>VM 角色移轉進度</figcaption></figure>
<figure><img src="site-a-20.webp" alt="移轉期間服務可存取性"><figcaption>移轉期間服務可存取性</figcaption></figure>
<figure><img src="site-a-21.webp" alt="連續 Ping 觀察"><figcaption>連續 Ping 觀察</figcaption></figure>
<figure><img src="site-a-22.webp" alt="移轉完成與 VM 角色狀態"><figcaption>移轉完成與 VM 角色狀態</figcaption></figure>
</div>
</details>

<details class="case-docs hv-gallery"><summary>廠區叢集・HPE Alletra 5010 驗收紀錄（18 張）</summary>
<div class="hv-gallery-grid">
<figure><img src="site-b-03.webp" alt="專案背景與設備拓撲"><figcaption>專案背景與設備拓撲</figcaption></figure>
<figure><img src="site-b-04.webp" alt="專案目標"><figcaption>專案目標</figcaption></figure>
<figure><img src="site-b-05.webp" alt="系統架構概述"><figcaption>系統架構概述</figcaption></figure>
<figure><img src="site-b-06.webp" alt="驗收項目總覽"><figcaption>驗收項目總覽</figcaption></figure>
<figure><img src="site-b-07.webp" alt="環境與硬體確認"><figcaption>環境與硬體確認</figcaption></figure>
<figure><img src="site-b-08.webp" alt="AD 網域與主機網路狀態"><figcaption>AD 網域與主機網路狀態</figcaption></figure>
<figure><img src="site-b-09.webp" alt="Alletra 監控儀表板"><figcaption>Alletra 監控儀表板</figcaption></figure>
<figure><img src="site-b-10.webp" alt="儲存磁碟區"><figcaption>儲存磁碟區</figcaption></figure>
<figure><img src="site-b-11.webp" alt="機箱、控制器與儲存設備狀態"><figcaption>機箱、控制器與儲存設備狀態</figcaption></figure>
<figure><img src="site-b-12.webp" alt="兩節點加入叢集"><figcaption>兩節點加入叢集</figcaption></figure>
<figure><img src="site-b-13.webp" alt="CSV 與磁碟見證"><figcaption>CSV 與磁碟見證</figcaption></figure>
<figure><img src="site-b-14.webp" alt="五組叢集網路"><figcaption>五組叢集網路</figcaption></figure>
<figure><img src="site-b-15.webp" alt="VM 移轉測試方法"><figcaption>VM 移轉測試方法</figcaption></figure>
<figure><img src="site-b-16.webp" alt="主機停機情境"><figcaption>主機停機情境</figcaption></figure>
<figure><img src="site-b-17.webp" alt="VM 角色移轉進度"><figcaption>VM 角色移轉進度</figcaption></figure>
<figure><img src="site-b-18.webp" alt="VM 服務運作狀態"><figcaption>VM 服務運作狀態</figcaption></figure>
<figure><img src="site-b-19.webp" alt="連續 Ping 觀察"><figcaption>連續 Ping 觀察</figcaption></figure>
<figure><img src="site-b-20.webp" alt="移轉完成與 VM 角色狀態"><figcaption>移轉完成與 VM 角色狀態</figcaption></figure>
</div>
</details>

<details class="case-docs hv-gallery"><summary>Hyper-V 操作與維運教學（15 張）</summary>
<div class="hv-gallery-grid">
<figure><img src="guide-03.webp" alt="叢集核心資源"><figcaption>叢集核心資源</figcaption></figure>
<figure><img src="guide-04.webp" alt="一般 VM 與叢集角色"><figcaption>一般 VM 與叢集角色</figcaption></figure>
<figure><img src="guide-05.webp" alt="叢集節點"><figcaption>叢集節點</figcaption></figure>
<figure><img src="guide-06.webp" alt="共用磁碟與見證"><figcaption>共用磁碟與見證</figcaption></figure>
<figure><img src="guide-07.webp" alt="網路用途與角色"><figcaption>網路用途與角色</figcaption></figure>
<figure><img src="guide-08.webp" alt="建立高可用性 VM"><figcaption>建立高可用性 VM</figcaption></figure>
<figure><img src="guide-09.webp" alt="VM 存放位置"><figcaption>VM 存放位置</figcaption></figure>
<figure><img src="guide-10.webp" alt="虛擬硬體世代"><figcaption>虛擬硬體世代</figcaption></figure>
<figure><img src="guide-11.webp" alt="記憶體配置"><figcaption>記憶體配置</figcaption></figure>
<figure><img src="guide-12.webp" alt="虛擬硬碟與 CSV"><figcaption>虛擬硬碟與 CSV</figcaption></figure>
<figure><img src="guide-13.webp" alt="安裝選項"><figcaption>安裝選項</figcaption></figure>
<figure><img src="guide-14.webp" alt="高可用性摘要"><figcaption>高可用性摘要</figcaption></figure>
<figure><img src="guide-15.webp" alt="VM 資源調配"><figcaption>VM 資源調配</figcaption></figure>
<figure><img src="guide-16.webp" alt="Live Migration 即時移轉"><figcaption>Live Migration 即時移轉</figcaption></figure>
<figure><img src="guide-17.webp" alt="Quick Migration 快速移轉"><figcaption>Quick Migration 快速移轉</figcaption></figure>
</div>
</details>

<details class="case-docs hv-gallery"><summary>MSA 2070 儲存健康監控與原廠紀錄（12 張）</summary>
<div class="hv-gallery-grid">
<figure><img src="msa-02.webp" alt="SMU 運作儀表板"><figcaption>SMU 運作儀表板</figcaption></figure>
<figure><img src="msa-03.webp" alt="磁碟群組抹除進度"><figcaption>磁碟群組抹除進度</figcaption></figure>
<figure><img src="msa-04.webp" alt="機箱健康狀態"><figcaption>機箱健康狀態</figcaption></figure>
<figure><img src="msa-05.webp" alt="第一輪風扇狀態"><figcaption>第一輪風扇狀態</figcaption></figure>
<figure><img src="msa-06.webp" alt="第一輪硬碟溫度"><figcaption>第一輪硬碟溫度</figcaption></figure>
<figure><img src="msa-07.webp" alt="第一輪機箱感測器"><figcaption>第一輪機箱感測器</figcaption></figure>
<figure><img src="msa-09.webp" alt="第二輪風扇狀態"><figcaption>第二輪風扇狀態</figcaption></figure>
<figure><img src="msa-10.webp" alt="第二輪硬碟溫度"><figcaption>第二輪硬碟溫度</figcaption></figure>
<figure><img src="msa-11.webp" alt="第二輪機箱感測器"><figcaption>第二輪機箱感測器</figcaption></figure>
<figure><img src="msa-13.webp" alt="第三輪風扇狀態"><figcaption>第三輪風扇狀態</figcaption></figure>
<figure><img src="msa-14.webp" alt="第三輪硬碟溫度"><figcaption>第三輪硬碟溫度</figcaption></figure>
<figure><img src="msa-15.webp" alt="第三輪機箱感測器"><figcaption>第三輪機箱感測器</figcaption></figure>
</div>
</details>

## 專案成果與經驗

本案完成兩座獨立的 Hyper-V 叢集及其共用儲存、網路分流與高可用性角色建置，並留下驗收及操作文件。這次經驗不只深化了我對網路與儲存相依性的理解，也讓我更重視叢集驗證、故障情境、環境健康度與交接文件的重要性。

對企業 IT 基礎架構而言，設備建置只是起點；能夠驗證、維護、擴充，才是真正能夠長期運作的架構。
