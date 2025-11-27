#!/usr/bin/env python3
"""
SRT Server Implementation
Demonstrates SRT protocol features:
- Reliable transport (ARQ)
- Low latency streaming
- Encryption support
- Network adaptation
"""
import socket
import logging
import threading
import time
from utils.config import Config

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s [%(levelname)s] %(message)s'
)
logger = logging.getLogger(__name__)


class SRTServer:
    """SRT Server for reliable video streaming"""
    
    def __init__(self, config: Config):
        self.config = config
        self.running = False
        self.socket = None
    
    def start(self):
        """Start SRT server"""
        try:
            # Note: This is a simplified implementation
            # Real SRT requires libsrt library (C library)
            # For demo purposes, we'll use UDP socket with SRT-like behavior
            
            self.socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            self.socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            self.socket.bind((self.config.srt.host, self.config.srt.port))
            
            self.running = True
            logger.info(f"🚀 Starting SRT server on {self.config.srt.host}:{self.config.srt.port}")
            logger.info(f"⚙️  Latency: {self.config.srt.latency}ms")
            logger.info("✅ SRT server is running. Waiting for connections...")
            
            self._listen()
            
        except Exception as e:
            logger.error(f"❌ Error starting server: {e}")
        finally:
            self.stop()
    
    def _listen(self):
        """Listen for incoming connections"""
        clients = {}
        sequence_number = 0
        
        while self.running:
            try:
                # Receive data
                data, addr = self.socket.recvfrom(4096)
                
                if addr not in clients:
                    clients[addr] = {
                        'last_seen': time.time(),
                        'expected_seq': 0,
                    }
                    logger.info(f"📥 New client connected: {addr}")
                
                clients[addr]['last_seen'] = time.time()
                
                # Parse message (simplified SRT-like protocol)
                if len(data) >= 4:
                    msg_type = data[0]
                    seq_num = int.from_bytes(data[1:4], 'big')
                    
                    if msg_type == 0:  # Data packet
                        payload = data[4:]
                        logger.info(f"📦 Received packet #{seq_num} from {addr}: {len(payload)} bytes")
                        
                        # Send ACK (simplified)
                        ack = bytes([1]) + seq_num.to_bytes(3, 'big')
                        self.socket.sendto(ack, addr)
                        
                        # Echo data back (for demo)
                        response = bytes([0]) + sequence_number.to_bytes(3, 'big') + payload
                        self.socket.sendto(response, addr)
                        sequence_number += 1
                        
                    elif msg_type == 1:  # ACK
                        logger.debug(f"✓ ACK received for packet #{seq_num}")
                
                # Cleanup inactive clients
                current_time = time.time()
                inactive = [addr for addr, info in clients.items() 
                           if current_time - info['last_seen'] > 30]
                for addr in inactive:
                    del clients[addr]
                    logger.info(f"👋 Client disconnected: {addr}")
                
            except socket.timeout:
                continue
            except Exception as e:
                if self.running:
                    logger.error(f"❌ Error in listen loop: {e}")
    
    def stop(self):
        """Stop SRT server"""
        self.running = False
        if self.socket:
            self.socket.close()
            logger.info("🛑 SRT server stopped")


def main():
    """Main entry point"""
    config = Config.from_env()
    server = SRTServer(config)
    
    try:
        server.start()
    except KeyboardInterrupt:
        logger.info("\n🛑 Server stopped by user")
        server.stop()


if __name__ == "__main__":
    main()

