# QUIC & SRT 技術演示專案

這是一個展示 QUIC (Quick UDP Internet Connections) 和 SRT (Secure Reliable Transport) 協議最新技術進展的可執行程式專案。

## 📋 專案概述

本專案包含以下功能模組：

1. **QUIC 協議演示**
   - QUIC 服務器和客戶端實現
   - 展示快速握手和內建加密特性
   - 支援 HTTP/3 風格的傳輸

2. **SRT 協議演示**
   - SRT 服務器和客戶端實現
   - 展示可靠傳輸和低延遲特性
   - 適用於視訊串流場景

3. **SRT over QUIC 概念演示**
   - 將 SRT 隧道化部署在 QUIC 之上
   - 結合兩者的優勢

## 🚀 快速開始

### 環境要求

- Python 3.8+
- pip

### 安裝依賴

```bash
pip install -r requirements.txt
```

### 運行示例

#### 1. QUIC 服務器和客戶端

**終端 1 - 啟動 QUIC 服務器：**
```bash
python quic_server.py
```

**終端 2 - 啟動 QUIC 客戶端：**
```bash
python quic_client.py
```

#### 2. SRT 服務器和客戶端

**終端 1 - 啟動 SRT 服務器：**
```bash
python srt_server.py
```

**終端 2 - 啟動 SRT 客戶端：**
```bash
python srt_client.py
```

#### 3. SRT over QUIC 演示

**終端 1 - 啟動 SRT over QUIC 服務器：**
```bash
python srt_over_quic_server.py
```

**終端 2 - 啟動 SRT over QUIC 客戶端：**
```bash
python srt_over_quic_client.py
```

#### 4. 使用主程式（整合所有功能）

```bash
python main.py --mode [quic|srt|srt-over-quic] --role [server|client]
```

## 📁 專案結構

```
quicSrt/
├── README.md                 # 專案說明文件
├── requirements.txt          # Python 依賴項
├── .gitignore               # Git 忽略文件
├── main.py                  # 主程式入口
├── quic_server.py           # QUIC 服務器實現
├── quic_client.py           # QUIC 客戶端實現
├── srt_server.py            # SRT 服務器實現
├── srt_client.py            # SRT 客戶端實現
├── srt_over_quic_server.py  # SRT over QUIC 服務器
├── srt_over_quic_client.py  # SRT over QUIC 客戶端
├── utils/
│   ├── __init__.py
│   ├── crypto.py            # 加密工具
│   └── config.py            # 配置管理
└── examples/
    └── streaming_demo.py    # 串流演示示例
```

## 🔧 技術特性

### QUIC 特性
- ✅ 基於 UDP 的快速傳輸
- ✅ 零 RTT 連接建立（已連接過的情況下）
- ✅ 內建 TLS 1.3 加密
- ✅ 解決隊頭阻塞問題
- ✅ 多路復用支援

### SRT 特性
- ✅ 可靠傳輸機制（ARQ）
- ✅ 低延遲視訊串流優化
- ✅ 加密支援
- ✅ 網路自適應

### SRT over QUIC
- ✅ 結合 QUIC 的快速握手
- ✅ 利用 SRT 的可靠性機制
- ✅ 雙層加密保護

## 📚 技術背景

### QUIC 最新進展
- HTTP/3 的普及和標準化
- WebTransport 的發展
- Datagram 擴展的推進
- DDoS 防禦機制的完善

### SRT 最新進展
- 在專業媒體領域的標準地位
- 與 QUIC 整合的探索（SRT-o-Q）
- 面對新協議（WHIP、MoQ）的挑戰

## 🤝 貢獻

歡迎提交 Issue 和 Pull Request！

## 📄 授權

MIT License

## 🔗 參考資源

- [QUIC 協議規範](https://datatracker.ietf.org/doc/html/rfc9000)
- [SRT 官方網站](https://www.srtalliance.org/)
- [HTTP/3 規範](https://datatracker.ietf.org/doc/html/rfc9114)

