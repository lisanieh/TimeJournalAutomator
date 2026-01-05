# TimeJournalAutomator

![Project Version](https://img.shields.io/badge/version-1.0.0-blue)
![Python Version](https://img.shields.io/badge/python-3.12%2B-green)
![License](https://img.shields.io/badge/license-MIT-lightgrey)

## 專案動機
在快節奏的學習與生活中，有效的時間管理是提升生產力的關鍵。本專案透過 Google Calendar API 串接，自動化地抓取使用者的日曆數據，並進行視覺化分析，幫助使用者量化其 **Work-Life Balance**，從而優化個人作息。

## 技術層面 (Tech Stack)
* **Backend:** Python 3.12+ (Flask 框架, Google API Client Library)
* **Frontend:** HTML5, CSS3 (Flexbox 佈局), JavaScript (ES6+, Chart.js 視覺化庫)
* **Authentication:** OAuth 2.0 授權機制
* **Architecture:** 前後端分離 (Decoupled Architecture)

## 核心功能
* **自動化資料抓取週期：** 系統自動精準計算「上一週」（週一 00:00 至週日 23:59）之行程數據，排除手動計算的時間誤差。
* **OAuth 2.0 授權與 Token 管理：** 實作動態 Token 偵測機制，當認證過期或失效（如 `RefreshError`）時，系統能自動清理舊 Token 並引導使用者重新登入。
* **Watchdog 背景監控機制：** 透過前端 `Heartbeat` (心跳訊號) 與後端 Threading 通訊，實現「關閉瀏覽器分頁即自動停止本地伺服器」的資源自動管理。
* **Work-Life Balance 量化模型：** 將日曆顏色標記分類為 `Work` (工作/學習)、`Life` (生理/日常) 與 `Relax` (休閒/運動) 三大指標，即時產出百分比佔比分析。



## 安裝與快速開始

### 1. 取得 Google API 憑證
1. 前往 [Google Cloud Console](https://console.cloud.google.com/)。
2. 建立新專案並啟用 **Google Calendar API**。
3. 設定「OAuth 同意畫面」並建立 **OAuth 2.0 用戶端 ID**。
4. 下載 JSON 憑證檔案，重新命名為 `credentials.json` 並放置於專案根目錄。

### 2. 安裝依賴庫
使用 pip 安裝必要的 Python 套件：
```bash
pip install --upgrade google-api-python-client google-auth-httplib2 google-auth-oauthlib flask
