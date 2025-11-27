# QUIC 協議快速參考表

## 📋 基本概念

| 項目 | 說明 |
|------|------|
| **全名** | Quick UDP Internet Connections |
| **基礎** | 基於 UDP 的傳輸協議 |
| **標準** | RFC 9000, RFC 9001 |
| **HTTP/3** | QUIC 是 HTTP/3 的傳輸層 |
| **加密** | 內建 TLS 1.3 |

## 🚀 核心特性

| 特性 | 描述 | 優勢 |
|------|------|------|
| **快速握手** | 0-RTT 連接建立（已連接過） | 減少延遲 |
| **內建加密** | TLS 1.3 整合 | 安全性更高 |
| **多路復用** | 多個獨立流 | 無隊頭阻塞 |
| **連接遷移** | 支援 IP 地址變更 | 移動網路友好 |
| **錯誤恢復** | 快速重傳機制 | 更好的性能 |

## 🔧 技術細節

### 連接建立

| 階段 | RTT | 說明 |
|------|-----|------|
| 首次連接 | 1-2 RTT | 需要完整握手 |
| 0-RTT | 0 RTT | 使用之前的安全上下文 |
| 1-RTT | 1 RTT | 使用新的連接 ID |

### 數據包格式

| 欄位 | 大小 | 說明 |
|------|------|------|
| Header | 變長 | 連接 ID、包號等 |
| Payload | 變長 | 實際數據 |
| AEAD | 16 bytes | 認證加密標籤 |

## 📊 與 TCP 對比

| 特性 | TCP | QUIC |
|------|-----|------|
| 握手延遲 | 1-3 RTT | 0-1 RTT |
| 加密 | 可選（TLS） | 內建（TLS 1.3） |
| 隊頭阻塞 | 有 | 無（多路復用） |
| 連接遷移 | 不支援 | 支援 |
| 傳輸層 | TCP | UDP |

## 🛠️ 本專案實現

### 服務器端

| 功能 | 文件 | 說明 |
|------|------|------|
| 服務器啟動 | `quic_server.py` | 使用 aioquic 實現 |
| HTTP/3 支援 | `quic_server.py` | H3Connection 處理 |
| 證書管理 | `utils/crypto.py` | 自動生成自簽名證書 |
| 配置 | `utils/config.py` | QUICConfig 類 |

### 客戶端

| 功能 | 文件 | 說明 |
|------|------|------|
| 客戶端連接 | `quic_client.py` | connect() 函數 |
| 請求發送 | `quic_client.py` | HTTP/3 GET 請求 |
| 事件處理 | `quic_client.py` | 異步事件循環 |

## 📝 常用命令

| 操作 | 命令 |
|------|------|
| 啟動服務器 | `python quic_server.py` |
| 啟動客戶端 | `python quic_client.py` |
| 使用主程式 | `python main.py --mode quic --role server` |
| 指定主機 | `python quic_client.py <hostname>` |

## 🔍 調試技巧

| 工具 | 用途 |
|------|------|
| Wireshark | 抓包分析（需要 QUIC 解碼器） |
| tcpdump | 網絡包捕獲 |
| 日誌級別 | 設置 `logging.DEBUG` |

## 📚 相關資源

| 資源 | 連結 |
|------|------|
| RFC 9000 | https://datatracker.ietf.org/doc/html/rfc9000 |
| RFC 9001 | https://datatracker.ietf.org/doc/html/rfc9001 |
| HTTP/3 RFC | https://datatracker.ietf.org/doc/html/rfc9114 |
| aioquic 文檔 | https://github.com/aiortc/aioquic |

## ⚙️ 配置選項

| 參數 | 默認值 | 說明 |
|------|--------|------|
| `host` | `0.0.0.0` | 綁定地址 |
| `port` | `4433` | 監聽端口 |
| `max_streams` | `100` | 最大流數量 |
| `idle_timeout` | `60.0` | 空閒超時（秒） |
| `verify_mode` | `0` | 證書驗證模式（0=禁用） |

## 🎯 應用場景

| 場景 | 適用性 | 原因 |
|------|--------|------|
| Web 瀏覽 | ⭐⭐⭐⭐⭐ | HTTP/3 標準 |
| 移動應用 | ⭐⭐⭐⭐⭐ | 連接遷移 |
| 視頻串流 | ⭐⭐⭐⭐ | 低延遲 |
| 遊戲 | ⭐⭐⭐⭐ | 快速響應 |
| API 調用 | ⭐⭐⭐⭐ | 多路復用 |

