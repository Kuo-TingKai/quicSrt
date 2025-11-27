# HTTP/3 快速參考表

## 📋 基本概念

| 項目 | 說明 |
|------|------|
| **全名** | Hypertext Transfer Protocol Version 3 |
| **標準** | RFC 9114 |
| **傳輸層** | QUIC (RFC 9000) |
| **前身** | HTTP/2 over TCP |
| **主要改進** | 基於 UDP，無隊頭阻塞 |

## 🚀 核心特性

| 特性 | 描述 | 優勢 |
|------|------|------|
| **基於 QUIC** | 使用 QUIC 作為傳輸 | 快速、可靠 |
| **內建加密** | TLS 1.3 必須 | 安全性高 |
| **多路復用** | 獨立流，無阻塞 | 並發性能好 |
| **快速握手** | 0-RTT 連接 | 低延遲 |
| **連接遷移** | 支援 IP 變更 | 移動友好 |

## 🔧 與 HTTP/2 對比

| 特性 | HTTP/2 | HTTP/3 |
|------|--------|--------|
| 傳輸層 | TCP | QUIC (UDP) |
| 加密 | 可選 | 必須 (TLS 1.3) |
| 隊頭阻塞 | 有（TCP 級） | 無 |
| 握手 | 多步 | 單步 |
| 連接遷移 | 不支援 | 支援 |

## 📊 請求/響應格式

### HTTP/3 請求頭

| 欄位 | 說明 | 示例 |
|------|------|------|
| `:method` | HTTP 方法 | `GET`, `POST` |
| `:scheme` | 協議方案 | `https` |
| `:authority` | 主機名和端口 | `example.com:443` |
| `:path` | 請求路徑 | `/api/data` |

### HTTP/3 響應頭

| 欄位 | 說明 | 示例 |
|------|------|------|
| `:status` | 狀態碼 | `200`, `404` |
| `content-type` | 內容類型 | `text/html` |

## 🛠️ 本專案實現

### 服務器端

| 功能 | 文件 | 類/函數 |
|------|------|---------|
| HTTP/3 連接 | `quic_server.py` | `H3Connection` |
| 請求處理 | `quic_server.py` | `handle_request()` |
| 響應發送 | `quic_server.py` | `send_headers()`, `send_data()` |
| 事件處理 | `quic_server.py` | `http_event_received()` |

### 客戶端

| 功能 | 文件 | 類/函數 |
|------|------|---------|
| HTTP/3 連接 | `quic_client.py` | `H3Connection` |
| 請求發送 | `quic_client.py` | `send_request()` |
| 響應接收 | `quic_client.py` | `http_event_received()` |

## 📝 狀態碼參考

| 狀態碼 | 說明 | 用途 |
|--------|------|------|
| `200` | OK | 成功 |
| `404` | Not Found | 資源不存在 |
| `500` | Internal Server Error | 服務器錯誤 |

## 🔍 事件類型

### 服務器端事件

| 事件 | 說明 | 處理 |
|------|------|------|
| `HeadersReceived` | 收到請求頭 | 解析路徑、方法 |
| `DataReceived` | 收到請求體 | 處理數據 |

### 客戶端事件

| 事件 | 說明 | 處理 |
|------|------|------|
| `HeadersReceived` | 收到響應頭 | 解析狀態碼 |
| `DataReceived` | 收到響應體 | 收集數據 |

## 📚 相關資源

| 資源 | 連結 |
|------|------|
| RFC 9114 | https://datatracker.ietf.org/doc/html/rfc9114 |
| QUIC RFC | https://datatracker.ietf.org/doc/html/rfc9000 |
| HTTP Semantics | https://datatracker.ietf.org/doc/html/rfc9110 |

## 🎯 使用場景

| 場景 | 適用性 | 原因 |
|------|--------|------|
| Web 瀏覽 | ⭐⭐⭐⭐⭐ | 標準協議 |
| API 調用 | ⭐⭐⭐⭐⭐ | 低延遲 |
| 移動應用 | ⭐⭐⭐⭐⭐ | 連接遷移 |
| 視頻串流 | ⭐⭐⭐⭐ | 多路復用 |
| 文件下載 | ⭐⭐⭐⭐ | 並發性能 |

## 💻 代碼示例

### 發送 GET 請求

```python
headers = [
    (b':method', b'GET'),
    (b':scheme', b'https'),
    (b':authority', b'example.com:443'),
    (b':path', b'/api/data'),
]
http.send_headers(stream_id, headers)
http.send_data(stream_id, b'', end_stream=True)
```

### 發送 POST 請求

```python
headers = [
    (b':method', b'POST'),
    (b':scheme', b'https'),
    (b':authority', b'example.com:443'),
    (b':path', b'/api/upload'),
    (b'content-type', b'application/json'),
]
http.send_headers(stream_id, headers)
http.send_data(stream_id, json_data, end_stream=True)
```

### 發送響應

```python
response_headers = [
    (b':status', b'200'),
    (b'content-type', b'text/plain'),
]
http.send_headers(stream_id, response_headers)
http.send_data(stream_id, response_body, end_stream=True)
```

## 🔐 安全考量

| 項目 | 說明 |
|------|------|
| **TLS 1.3** | HTTP/3 必須使用 |
| **證書驗證** | 生產環境應啟用 |
| **自簽名證書** | 僅用於開發/測試 |

## ⚙️ 配置選項

| 參數 | 說明 | 默認值 |
|------|------|--------|
| `alpn_protocols` | ALPN 協議列表 | `H3_ALPN` |
| `verify_mode` | 證書驗證 | `0` (測試) |
| `max_streams` | 最大流數 | `100` |

