#!/bin/bash
# Quick demo script for QUIC & SRT project

echo "=========================================="
echo "QUIC & SRT 技術演示專案"
echo "=========================================="
echo ""

# Check if Python is available
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed"
    exit 1
fi

# Check if dependencies are installed
if ! python3 -c "import aioquic" 2>/dev/null; then
    echo "📦 Installing dependencies..."
    pip3 install -r requirements.txt
fi

echo ""
echo "選擇要運行的演示："
echo "1. QUIC 服務器和客戶端"
echo "2. SRT 服務器和客戶端"
echo "3. SRT over QUIC 服務器和客戶端"
echo "4. 串流演示"
echo ""
read -p "請選擇 (1-4): " choice

case $choice in
    1)
        echo ""
        echo "🚀 啟動 QUIC 服務器..."
        echo "在另一個終端運行: python3 quic_client.py"
        python3 quic_server.py
        ;;
    2)
        echo ""
        echo "🚀 啟動 SRT 服務器..."
        echo "在另一個終端運行: python3 srt_client.py"
        python3 srt_server.py
        ;;
    3)
        echo ""
        echo "🚀 啟動 SRT over QUIC 服務器..."
        echo "在另一個終端運行: python3 srt_over_quic_client.py"
        python3 srt_over_quic_server.py
        ;;
    4)
        echo ""
        echo "📹 運行串流演示..."
        python3 examples/streaming_demo.py
        ;;
    *)
        echo "❌ 無效的選擇"
        exit 1
        ;;
esac

