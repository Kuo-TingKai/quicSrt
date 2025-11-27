#!/usr/bin/env python3
"""
SRT Client Implementation
Demonstrates SRT protocol client features
"""
import socket
import logging
import time
import sys
from utils.config import Config

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s [%(levelname)s] %(message)s'
)
logger = logging.getLogger(__name__)


class SRTClient:
    """SRT Client for reliable video streaming"""
    
    def __init__(self, config: Config, server_host: str = "localhost"):
        self.config = config
        self.server_host = server_host
        self.server_port = config.srt.port
        self.socket = None
        self.sequence_number = 0
        self.expected_ack = {}
    
    def connect(self):
        """Connect to SRT server"""
        try:
            self.socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            self.socket.settimeout(5.0)
            
            logger.info(f"🔌 Connecting to SRT server at {self.server_host}:{self.server_port}")
            
            # Send connection request (simplified)
            connect_msg = b'CONNECT'
            self.socket.sendto(connect_msg, (self.server_host, self.server_port))
            
            # Wait for response
            try:
                data, addr = self.socket.recvfrom(1024)
                logger.info(f"✅ Connected to SRT server at {addr}")
                return True
            except socket.timeout:
                logger.warning("⚠️  No response from server, continuing anyway...")
                return True
                
        except Exception as e:
            logger.error(f"❌ Connection error: {e}")
            return False
    
    def send_data(self, data: bytes):
        """Send data with reliability mechanism"""
        if not self.socket:
            logger.error("❌ Not connected to server")
            return False
        
        try:
            # Create packet (simplified SRT-like format)
            # Format: [type(1 byte)][seq_num(3 bytes)][payload]
            packet = bytes([0]) + self.sequence_number.to_bytes(3, 'big') + data
            
            # Send packet
            self.socket.sendto(packet, (self.server_host, self.server_port))
            logger.info(f"📤 Sent packet #{self.sequence_number}: {len(data)} bytes")
            
            # Store for retransmission if needed
            self.expected_ack[self.sequence_number] = {
                'data': packet,
                'timestamp': time.time(),
                'retries': 0,
            }
            
            # Wait for ACK
            try:
                ack_data, addr = self.socket.recvfrom(1024)
                if len(ack_data) >= 4 and ack_data[0] == 1:
                    ack_seq = int.from_bytes(ack_data[1:4], 'big')
                    if ack_seq in self.expected_ack:
                        del self.expected_ack[ack_seq]
                        logger.info(f"✓ ACK received for packet #{ack_seq}")
            except socket.timeout:
                logger.warning(f"⚠️  ACK timeout for packet #{self.sequence_number}")
            
            self.sequence_number += 1
            return True
            
        except Exception as e:
            logger.error(f"❌ Send error: {e}")
            return False
    
    def receive_data(self, timeout: float = 1.0):
        """Receive data from server"""
        if not self.socket:
            return None
        
        try:
            self.socket.settimeout(timeout)
            data, addr = self.socket.recvfrom(4096)
            
            if len(data) >= 4:
                msg_type = data[0]
                seq_num = int.from_bytes(data[1:4], 'big')
                payload = data[4:]
                
                if msg_type == 0:  # Data packet
                    logger.info(f"📥 Received packet #{seq_num}: {len(payload)} bytes")
                    return payload
            
            return None
            
        except socket.timeout:
            return None
        except Exception as e:
            logger.error(f"❌ Receive error: {e}")
            return None
    
    def close(self):
        """Close connection"""
        if self.socket:
            self.socket.close()
            logger.info("👋 Connection closed")


def main():
    """Main entry point"""
    config = Config.from_env()
    server_host = sys.argv[1] if len(sys.argv) > 1 else "localhost"
    
    client = SRTClient(config, server_host)
    
    try:
        if not client.connect():
            return
        
        # Send test messages
        test_messages = [
            b"Hello from SRT client!",
            b"SRT features:",
            b"- Reliable transport (ARQ)",
            b"- Low latency streaming",
            b"- Encryption support",
        ]
        
        for msg in test_messages:
            client.send_data(msg)
            time.sleep(0.5)
            
            # Try to receive response
            response = client.receive_data()
            if response:
                logger.info(f"📄 Response: {response.decode('utf-8', errors='ignore')}")
        
        logger.info("✅ Test completed successfully")
        
    except KeyboardInterrupt:
        logger.info("\n🛑 Client stopped by user")
    except Exception as e:
        logger.error(f"❌ Error: {e}")
    finally:
        client.close()


if __name__ == "__main__":
    main()

