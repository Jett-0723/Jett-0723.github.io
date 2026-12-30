---
title: "製造業｜地端郵件系統移轉至 Openfind MailCloud"
summary: "協助客戶將既有地端 Mail Server 遷移至網擎 MailCloud，涵蓋帳號、群組與通訊錄建置、郵件安全政策、DNS MX／SPF／DKIM 異動，以及切換後驗證。"
description: "企業地端郵件雲端化專案，涵蓋 Openfind MailCloud、OSecure MG、雙系統並行遷移策略、DNS 郵件安全與 Webmail／Outlook 驗證。"
category: "IT 基礎架構"
categories: ["infra", "security", "network"]
tech: "Openfind MailCloud · OSecure MG · DNS · SPF · DKIM · Outlook"
weight: 50
draft: false
---

<div class="case-metrics">
<div><strong>On-Prem</strong><span>原地端郵件系統</span></div>
<div><strong>MailCloud</strong><span>Openfind 雲端郵件服務</span></div>
<div><strong>MX / SPF / DKIM</strong><span>DNS 切換與郵件安全</span></div>
</div>

## 專案背景與目標

客戶原先採用地端自建郵件伺服器，本案將郵件服務遷移至網擎（Openfind）MailCloud，搭配 OSecure MG 郵件安全閘道，目標為降低地端設備維運負擔、提升郵件服務穩定性與安全管理能力，並維持切換期間的日常郵件作業。

原郵件伺服器廠牌未留存可靠紀錄，因此本案例以實際遷移流程、郵件安全設定及切換驗證為主，不推測原平台。

## 我的參與與技術範圍

| 作業階段 | 協助內容 |
|---|---|
| 郵件環境建置 | 建立郵件帳號、群組及通訊錄，協助 Outlook 連線設定 |
| 權限及安全管理 | 設定使用者等級權限、Spam 黑白名單，依需求規劃郵件過濾 |
| DNS 郵件驗證 | 設定 SPF 與 DKIM；規劃 MX 記錄切換至 OSecure MG |
| 正式切換及驗收 | 協助 Webmail、Outlook 登入測試、信件移轉確認與內外部郵件收發測試 |
| 切換後觀察 | 檢視 DNS 查詢回應及新系統郵件收發狀態，協助問題排除 |

## 郵件路由與遷移架構

<div class="case-diagram" aria-label="郵件切換後的入站郵件概念流程">
<div class="case-diagram-kicker">INBOUND MAIL FLOW</div>
<div class="case-node case-node-muted"><b>Internet / 外部寄件者</b><small>依收件網域查詢 MX Record</small></div>
<div class="case-line"></div>
<div class="case-node"><b>OSecure MG</b><small>郵件安全閘道 · Spam 過濾 · 黑白名單</small></div>
<div class="case-line"></div>
<div class="case-node case-node-highlight"><b>Openfind MailCloud</b><small>雲端郵件信箱 · Webmail / Outlook</small></div>
<div class="case-diagram-foot">入站郵件邏輯示意，非客戶實際網路拓樸；SPF 與 DKIM 另透過 DNS 進行郵件身分驗證。</div>
</div>

## 雙系統並行遷移策略

郵件系統不同於一般應用程式，MX 異動後各地 DNS 解析器的快取可能尚未同步更新。遷移期間，既有郵件資料、終端使用方式及新信收發皆須納入考量。

根據本案作業簡報，採用規劃約兩週的雙系統並行（Dual-Track）過渡模式，避免在尚未確認郵件移轉狀態時直接停用舊環境。

<div class="case-process">
<div><b>01　前置建置</b><span>完成新雲端郵件環境、帳號群組、權限及 DNS 郵件驗證紀錄。</span></div>
<div><b>02　MX 切換</b><span>將新進郵件的路由指向 OSecure MG；過渡期間保留舊系統，以因應 DNS 快取仍可能導向舊端的情況。</span></div>
<div><b>03　雙系統過渡</b><span>讓使用者透過新 Webmail 處理新信，保留原 Outlook 作為舊信查詢；背景執行歷史郵件移轉並確認結果。</span></div>
<div><b>04　正式收斂</b><span>待郵件同步及新系統穩定性確認後，再協助 Outlook 改指向 MailCloud，完成後續交付。</span></div>
</div>

過渡期長度為文件中的作業規劃，不代表已驗證實際完成時間，也不宣稱整體遷移零中斷或零遺失。

## DNS 與郵件安全設定

| 記錄／安全項目 | 本案設定與目的 |
|---|---|
| MX（Mail Exchanger） | 將入站郵件指向新郵件安全閘道；設定優先順序為 10、20 的兩筆 MX 紀錄 |
| SPF（TXT） | 定義允許代表網域寄信的來源，以供收件端進行寄件授權比對 |
| DKIM（本案採 CNAME 指向服務商） | 對應雲端服務商 DKIM 公開驗證資訊，供收件端進行郵件簽章驗證 |
| DMARC | 作業文件明確記載本階段暫不設定，保留為後續可評估項目 |
| 使用者等級與 Spam 黑白名單 | 依郵件使用需求設定權限與垃圾郵件管控規則 |

![DNS MX、CNAME 與 TXT 記錄設定畫面](dns-records.png)

*原始 DNS 管理介面之相關記錄局部截圖，客戶網域已遮蔽；保留郵件安全閘道目標、優先級及記錄類型。原圖的 TXT 值顯示不完整，並非可直接套用的完整設定內容。*

## Outlook 與 Webmail 使用者切換

完成雲端信箱與使用者環境建置後，協助設定 Outlook 的內送與外寄郵件伺服器、郵件協定、加密連線及完整郵件帳號。過渡期則提供 MailCloud Webmail 存取方式，作為使用者收發新郵件的管道。

![Outlook POP／IMAP 帳戶與郵件伺服器設定](outlook-settings.png)

*實際 Outlook 設定畫面，保留本案 IMAP 與 SMTP 服務資訊，帳號、使用者名稱及密碼欄位已遮蔽。*

## 技術挑戰：DNS MX 快取與切換確認

### 切換初期仍查到原有的 MX

MX 調整後，作業紀錄顯示不同 DNS 解析器起初仍回傳舊郵件伺服器資訊。因此不能只以 DNS 管理後台的設定值判斷切換成功，必須實際查詢解析結果並搭配郵件收發測試。

![切換初期兩組 DNS 解析器回傳原有 MX 記錄](mx-before.png)

*現場查詢畫面：兩組解析器當時仍回傳舊主機的 MX。客戶網域、主機名稱及本機使用者資訊已遮蔽。*

### 次日確認新 MX 已生效

次日再次查詢，作業紀錄顯示新 MX 已指向 MailCloud 的兩組郵件安全閘道，優先級分別為 10 與 20，確認該次查詢已取得新的解析結果。DNS 的實際生效速度依各解析器快取與 TTL 而異，不能以單一查詢保證全球解析器皆已更新。

![切換後 MX 記錄指向新的郵件安全閘道](mx-after.png)

*次日查詢佐證：新 MX 目標及優先級已顯示，網域、使用者名稱及 IP 位址已遮蔽。*

## 驗收與交付

專案驗收以「實際可登入、可收發、可正確解析，以及信件移轉確認」為檢查重點。

| 驗收項目 | 本公開案例所能呈現的佐證 |
|---|---|
| DNS MX 切換 | 提供切換初期與次日的 MX 查詢畫面，顯示新 MX 目標 |
| SPF / DKIM | DNS 記錄畫面可見對應記錄類型；未附個別郵件的 Authentication-Results 完整結果 |
| Webmail／Outlook 登入 | 包含登入介面、Outlook 設定畫面及切換作業說明 |
| 外部信件接收 | 提供 Webmail 內收到的外部切換測試信畫面 |
| 歷史信件移轉及收發測試 | 屬於協助執行的驗收範圍，未公開完整郵件清單或全量遷移比對結果 |

![外部測試郵件成功進入新系統的測試畫面](mail-receipt.png)

*實際切換測試信的內容截圖，已去除寄件帳號、日期及簽名聯絡資訊；此畫面佐證該封測試郵件的接收，不代表每個信箱或所有方向的測試均通過。*

## 工程心得

郵件遷移的關鍵不只是變更伺服器位址，而是管理 DNS 解析、郵件流向、歷史資料、使用者端設定及郵件安全機制之間的關係。透過雙系統並行、實際查詢比對及郵件收發驗證，可讓切換過程具備較清楚的檢查點與問題排除依據。

本案公開版保留工程流程與去識別化的實際畫面，未公開公司名稱、客戶網域、個人帳號、密碼、原始郵件清單或完整操作簡報。
