# SRT over QUIC 快速參考表

## 📋 基本概念

| 項目 | 說明 |
|------|------|
| **概念** | 將 SRT 封包隧道化在 QUIC 之上 |
| **縮寫** | SRT-o-Q |
| **狀態** | 概念演示/實驗性 |
| **目的** | 結合兩種協議的優勢 |

## 🚀 設計理念

| 層級 | 協議 | 提供功能 |
|------|------|----------|
| **應用層** | SRT | 可靠性、低延遲優化 |
| **傳輸層** | QUIC | 快速握手、內建加密 |
| **網路層** | UDP/IP | 基礎傳輸 |

## 💡 優勢組合

| QUIC 優勢 | SRT 優勢 | 組合效果 |
|-----------|----------|----------|
| 快速握手 (0-RTT) | ARQ 可靠性 | 快速且可靠 |
| TLS 1.3 加密 | AES 加密 | 雙層加密 |
| 多路復用 | 低延遲優化 | 高效串流 |
| 連接遷移 | 網路適應 | 移動友好 |

## 🔧 實現架構

### 封裝流程

| 步驟 | 操作 | 說明 |
|------|------|------|
| 1 | 創建 SRT 包 | 應用層數據 + SRT 頭 |
| 2 | 封裝到 QUIC | SRT 包作為 QUIC 流數據 |
| 3 | QUIC 處理 | 加密、多路復用 |
| 4 | UDP 傳輸 | 發送到網路 |

### 解封流程

| 步驟 | 操作 | 說明 |
|------|------|------|
| 1 | UDP 接收 | 接收 QUIC 包 |
| 2 | QUIC 處理 | 解密、重組流 |
| 3 | 提取 SRT 包 | 從 QUIC 流中提取 |
| 4 | SRT 處理 | ARQ、重排序 |

## 🛠️ 本專案實現

### 服務器端

| 功能 | 文件 | 說明 |
|------|------|------|
| 服務器啟動 | `srt_over_quic_server.py` | QUIC 服務器 |
| SRT 包處理 | `srt_over_quic_server.py` | 從 QUIC 流提取 |
| 流管理 | `srt_over_quic_server.py` | 追蹤 SRT 流 |
| HTTP/3 路由 | `srt_over_quic_server.py` | `/srt/{id}` 路徑 |

### 客戶端

| 功能 | 文件 | 說明 |
|------|------|------|
| 客戶端連接 | `srt_over_quic_client.py` | QUIC 連接 |
| SRT 包創建 | `srt_over_quic_client.py` | 創建 SRT 格式包 |
| 封裝發送 | `srt_over_quic_client.py` | 通過 QUIC 發送 |
| 響應處理 | `srt_over_quic_client.py` | 接收確認 |

### 包格式

| 層級 | 格式 | 說明 |
|------|------|------|
| **SRT 層** | `[Header(16B)][Payload]` | SRT 包結構 |
| **QUIC 層** | HTTP/3 POST 請求 | 封裝在 QUIC 流中 |
| **傳輸層** | UDP 包 | 最終傳輸格式 |

## 📝 使用示例

### 服務器啟動

| 命令 | 說明 |
|------|------|
| `python srt_over_quic_server.py` | 直接啟動 |
| `python main.py --mode srt-over-quic --role server` | 使用主程式 |

### 客戶端連接

| 命令 | 說明 |
|------|------|
| `python srt_over_quic_client.py` | 連接到 localhost |
| `python srt_over_quic_client.py <host>` | 指定主機 |

## 🔍 技術細節

### HTTP/3 路由

| 路徑 | 方法 | 說明 |
|------|------|------|
| `/srt/{id}` | POST | SRT 流 ID |
| Headers | `x-srt-latency` | SRT 延遲設置 |
| Content-Type | `application/octet-stream` | 二進制數據 |

### SRT 包頭格式（簡化）

| 欄位 | 大小 | 說明 |
|------|------|------|
| Magic | 4 bytes | `SRT1` |
| Sequence | 4 bytes | 序列號 |
| Length | 4 bytes | 負載長度 |
| Flags | 4 bytes | 標誌位 |

## 📊 性能考量

| 指標 | QUIC | SRT | SRT-o-Q |
|------|------|-----|---------|
| 握手延遲 | 0-1 RTT | 1 RTT | 0-1 RTT |
| 加密開銷 | TLS 1.3 | AES | 雙層 |
| 可靠性 | 流級 | 包級 | 雙層 |
| 延遲 | 低 | 極低 | 低-極低 |

## ⚠️ 注意事項

| 項目 | 說明 |
|------|------|
| **實驗性** | 這是概念演示，非生產就緒 |
| **開銷** | 雙層封裝增加開銷 |
| **複雜性** | 實現和調試更複雜 |
| **標準化** | 尚未標準化 |

## 🎯 適用場景

| 場景 | 適用性 | 說明 |
|------|--------|------|
| 概念驗證 | ⭐⭐⭐⭐⭐ | 展示技術可行性 |
| 研究開發 | ⭐⭐⭐⭐ | 探索新方案 |
| 生產環境 | ⭐⭐ | 需要更多測試 |
| 移動串流 | ⭐⭐⭐ | 結合兩者優勢 |

## 📚 相關資源

| 資源 | 說明 |
|------|------|
| QUIC RFC | RFC 9000, 9001 |
| SRT 文檔 | SRT Alliance |
| HTTP/3 RFC | RFC 9114 |
| 本專案 | 查看代碼實現 |

## 🔮 未來發展

| 方向 | 可能性 | 說明 |
|------|--------|------|
| 標準化 | ⭐⭐⭐ | 需要 IETF 討論 |
| 優化實現 | ⭐⭐⭐⭐ | 減少開銷 |
| 生產應用 | ⭐⭐ | 需要更多驗證 |
| 替代方案 | ⭐⭐⭐⭐ | MoQ (Media over QUIC) |

## 💻 代碼示例

### 服務器端關鍵代碼

```python
# 接收 SRT 包
if isinstance(event, DataReceived):
    srt_packet = event.data
    # 處理 SRT 包
    process_srt_packet(srt_packet)
```

### 客戶端關鍵代碼

```python
# 創建 SRT 包
srt_packet = create_srt_packet(payload, sequence)
# 通過 QUIC 發送
http.send_data(stream_id, srt_packet)
```

