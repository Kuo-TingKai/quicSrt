# 專案結構快速參考表

## 📁 目錄結構

| 目錄/文件 | 說明 | 類型 |
|-----------|------|------|
| `/` | 專案根目錄 | 目錄 |
| `main.py` | 主程式入口 | Python |
| `README.md` | 專案說明文檔 | Markdown |
| `requirements.txt` | Python 依賴項 | 文本 |
| `.gitignore` | Git 忽略規則 | 文本 |
| `run_demo.sh` | 快速演示腳本 | Shell |
| `docs/` | 文檔目錄 | 目錄 |
| `examples/` | 示例代碼 | 目錄 |
| `utils/` | 工具模組 | 目錄 |
| `certs/` | 證書目錄（自動生成） | 目錄 |

## 🔧 核心模組

### QUIC 模組

| 文件 | 功能 | 類/函數 |
|------|------|---------|
| `quic_server.py` | QUIC 服務器 | `QUICServerProtocol` |
| `quic_client.py` | QUIC 客戶端 | `QUICClientProtocol` |

### SRT 模組

| 文件 | 功能 | 類/函數 |
|------|------|---------|
| `srt_server.py` | SRT 服務器 | `SRTServer` |
| `srt_client.py` | SRT 客戶端 | `SRTClient` |

### SRT over QUIC 模組

| 文件 | 功能 | 類/函數 |
|------|------|---------|
| `srt_over_quic_server.py` | SRT-o-Q 服務器 | `SRTOverQUICServerProtocol` |
| `srt_over_quic_client.py` | SRT-o-Q 客戶端 | `SRTOverQUICClientProtocol` |

## 🛠️ 工具模組

### utils/ 目錄

| 文件 | 功能 | 主要類/函數 |
|------|------|-------------|
| `config.py` | 配置管理 | `Config`, `QUICConfig`, `SRTConfig` |
| `crypto.py` | 加密工具 | `generate_self_signed_cert()`, `ensure_certificates_exist()` |
| `__init__.py` | 包初始化 | - |

## 📚 文檔目錄

### docs/ 目錄

| 文件 | 內容 |
|------|------|
| `QUIC_CheatSheet.md` | QUIC 協議快速參考 |
| `SRT_CheatSheet.md` | SRT 協議快速參考 |
| `SRT_over_QUIC_CheatSheet.md` | SRT over QUIC 快速參考 |
| `HTTP3_CheatSheet.md` | HTTP/3 快速參考 |
| `Project_Structure_CheatSheet.md` | 本文件 |

## 🎯 示例代碼

### examples/ 目錄

| 文件 | 功能 |
|------|------|
| `streaming_demo.py` | 串流演示示例 |
| `__init__.py` | 包初始化 |

## 📝 配置文件

| 文件 | 用途 | 格式 |
|------|------|------|
| `requirements.txt` | Python 依賴 | pip 格式 |
| `.gitignore` | Git 忽略規則 | Git 格式 |

## 🔑 環境變數

| 變數名 | 說明 | 默認值 |
|--------|------|--------|
| `QUIC_HOST` | QUIC 服務器地址 | `0.0.0.0` |
| `QUIC_PORT` | QUIC 服務器端口 | `4433` |
| `QUIC_CERT_FILE` | 證書文件路徑 | `None` |
| `QUIC_KEY_FILE` | 私鑰文件路徑 | `None` |
| `SRT_HOST` | SRT 服務器地址 | `0.0.0.0` |
| `SRT_PORT` | SRT 服務器端口 | `8888` |
| `SRT_LATENCY` | SRT 延遲（毫秒） | `20` |
| `SRT_PASSPHRASE` | SRT 加密密碼 | `None` |

## 🚀 運行方式

### 直接運行

| 命令 | 說明 |
|------|------|
| `python quic_server.py` | 啟動 QUIC 服務器 |
| `python quic_client.py` | 啟動 QUIC 客戶端 |
| `python srt_server.py` | 啟動 SRT 服務器 |
| `python srt_client.py` | 啟動 SRT 客戶端 |

### 使用主程式

| 命令 | 說明 |
|------|------|
| `python main.py --mode quic --role server` | QUIC 服務器 |
| `python main.py --mode quic --role client` | QUIC 客戶端 |
| `python main.py --mode srt --role server` | SRT 服務器 |
| `python main.py --mode srt --role client` | SRT 客戶端 |
| `python main.py --mode srt-over-quic --role server` | SRT-o-Q 服務器 |
| `python main.py --mode srt-over-quic --role client` | SRT-o-Q 客戶端 |

### 使用腳本

| 命令 | 說明 |
|------|------|
| `./run_demo.sh` | 互動式演示腳本 |

## 📦 依賴項

| 包名 | 版本 | 用途 |
|------|------|------|
| `aioquic` | >=0.9.20 | QUIC 協議實現 |
| `h3` | >=0.1.1 | HTTP/3 支援 |
| `cryptography` | >=41.0.0 | 加密和證書 |
| `certifi` | >=2023.7.22 | CA 證書 |
| `click` | >=8.1.7 | CLI 參數解析 |

## 🔍 文件說明

### 主程式 (main.py)

| 功能 | 實現 |
|------|------|
| 統一入口 | `main()` 函數 |
| 參數解析 | `click` 庫 |
| 模式選擇 | `--mode` 參數 |
| 角色選擇 | `--role` 參數 |

### 配置管理 (utils/config.py)

| 類 | 功能 |
|----|------|
| `QUICConfig` | QUIC 配置 |
| `SRTConfig` | SRT 配置 |
| `Config` | 主配置類 |
| `Config.from_env()` | 從環境變數載入 |

### 加密工具 (utils/crypto.py)

| 函數 | 功能 |
|------|------|
| `generate_self_signed_cert()` | 生成自簽名證書 |
| `ensure_certificates_exist()` | 確保證書存在 |

## 📊 數據流

### QUIC 數據流

```
Client → QUIC Connection → HTTP/3 → Server
```

### SRT 數據流

```
Client → UDP Socket → SRT Protocol → Server
```

### SRT over QUIC 數據流

```
Client → SRT Packet → QUIC Stream → HTTP/3 → Server
```

## 🎯 開發指南

| 任務 | 文件 | 說明 |
|------|------|------|
| 添加新協議 | 新建 `xxx_server.py` | 實現服務器邏輯 |
| 修改配置 | `utils/config.py` | 更新配置類 |
| 添加工具 | `utils/` | 創建新工具模組 |
| 添加示例 | `examples/` | 創建示例代碼 |
| 更新文檔 | `docs/` | 更新 cheat sheet |

