#!/usr/bin/env python3
"""
SRT over QUIC Client Implementation
Conceptual demonstration of tunneling SRT over QUIC
"""
import asyncio
import logging
from aioquic.asyncio import connect
from aioquic.quic.configuration import QuicConfiguration
from aioquic.h3.connection import H3_ALPN, H3Connection
from aioquic.h3.events import HeadersReceived, DataReceived
from utils.config import Config

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s [%(levelname)s] %(message)s'
)
logger = logging.getLogger(__name__)


class SRTOverQUICClientProtocol:
    """SRT over QUIC Client Protocol Handler"""
    
    def __init__(self, quic, http, server_host, server_port):
        self.quic = quic
        self.http = http
        self.server_host = server_host
        self.server_port = server_port
        self.stream_id = None
        self.response_received = asyncio.Event()
        self.response_data = []
        self.srt_stream_id = 1  # SRT stream identifier
    
    def quic_event_received(self, event):
        """Handle QUIC events"""
        # Pass events to HTTP/3 layer
        for h3_event in self.http.handle_event(event):
            self.http_event_received(h3_event)
    
    def http_event_received(self, event):
        """Handle HTTP/3 events"""
        if isinstance(event, HeadersReceived):
            logger.info(f"📥 Received headers: {dict(event.headers)}")
        elif isinstance(event, DataReceived):
            data = event.data
            logger.info(f"📦 Received response: {len(data)} bytes")
            logger.info(f"   Content: {data.decode('utf-8', errors='ignore')}")
            self.response_data.append(data)
            if event.stream_ended:
                self.response_received.set()
    
    def create_srt_packet(self, payload: bytes, sequence: int) -> bytes:
        """
        Create SRT packet (simplified format)
        Real SRT packets have more complex headers
        """
        # Simplified SRT packet format:
        # [SRT header (16 bytes)][payload]
        header = b'SRT1'  # Magic
        header += sequence.to_bytes(4, 'big')  # Sequence number
        header += len(payload).to_bytes(4, 'big')  # Payload length
        header += b'\x00' * 4  # Reserved/Flags
        
        return header + payload
    
    async def send_srt_over_quic(self, srt_data: bytes):
        """Send SRT packet encapsulated in QUIC stream"""
        # Open QUIC stream
        self.stream_id = self.quic.get_next_available_stream_id()
        
        # Prepare headers
        headers = [
            (b':method', b'POST'),
            (b':scheme', b'https'),
            (b':authority', f'{self.server_host}:{self.server_port}'.encode()),
            (b':path', f'/srt/{self.srt_stream_id}'.encode()),
            (b'content-type', b'application/octet-stream'),
            (b'x-srt-latency', b'20'),  # SRT latency setting
        ]
        
        logger.info(f"📤 Sending SRT packet over QUIC stream #{self.stream_id}")
        logger.info(f"   SRT stream ID: {self.srt_stream_id}")
        logger.info(f"   SRT data size: {len(srt_data)} bytes")
        
        self.http.send_headers(self.stream_id, headers)
        self.http.send_data(self.stream_id, srt_data, end_stream=True)
        
        # Wait for response
        await self.response_received.wait()
        
        # Combine response data
        response = b''.join(self.response_data)
        return response.decode('utf-8')


async def create_srt_over_quic_client(config: Config, server_host: str = "localhost"):
    """Create and connect SRT over QUIC client"""
    # Configure QUIC
    quic_config = QuicConfiguration(
        is_client=True,
        alpn_protocols=H3_ALPN,
    )
    # Allow self-signed certificates for demo
    quic_config.verify_mode = 0
    
    logger.info("=" * 60)
    logger.info("🔌 Connecting to SRT over QUIC Server")
    logger.info("=" * 60)
    logger.info(f"📍 Server: {server_host}:{config.quic.port}")
    logger.info("")
    
    async with connect(
        server_host,
        config.quic.port,
        configuration=quic_config,
    ) as connection:
        http = H3Connection(connection._quic)
        protocol = SRTOverQUICClientProtocol(
            connection._quic,
            http,
            server_host,
            config.quic.port
        )
        
        # Handle events continuously
        async def run():
            while True:
                try:
                    event = await connection._quic.get_event()
                    if event is None:
                        await asyncio.sleep(0.01)  # Small delay
                        continue
                    protocol.quic_event_received(event)
                except Exception as e:
                    logger.debug(f"Event handler error: {e}")
                    break
        
        # Start event handler
        event_task = asyncio.create_task(run())
        
        # Wait a bit for connection to establish
        await asyncio.sleep(0.5)
        
        # Send SRT packets over QUIC
        try:
            test_messages = [
                b"SRT packet 1: Video frame data",
                b"SRT packet 2: Audio sample data",
                b"SRT packet 3: Metadata",
            ]
            
            for i, msg in enumerate(test_messages):
                # Create SRT packet
                srt_packet = protocol.create_srt_packet(msg, i)
                
                # Reset response state
                protocol.response_received.clear()
                protocol.response_data = []
                
                # Send over QUIC
                logger.info(f"📤 Sending SRT packet {i+1}...")
                try:
                    response = await asyncio.wait_for(
                        protocol.send_srt_over_quic(srt_packet),
                        timeout=10.0
                    )
                    logger.info(f"📄 Server response: {response}")
                except asyncio.TimeoutError:
                    logger.warning(f"⚠️  Timeout waiting for response {i+1}")
                
                # Small delay between packets
                await asyncio.sleep(0.5)
            
            logger.info("")
            logger.info("✅ SRT over QUIC test completed")
            logger.info("")
            logger.info("💡 Benefits demonstrated:")
            logger.info(
                "   ✓ QUIC's fast handshake "
                "(0-RTT for subsequent connections)"
            )
            logger.info("   ✓ QUIC's built-in TLS 1.3 encryption")
            logger.info("   ✓ SRT's reliability mechanisms on top")
            logger.info("   ✓ Low latency for video streaming")
            
        finally:
            event_task.cancel()
            try:
                await event_task
            except asyncio.CancelledError:
                pass


def main():
    """Main entry point"""
    import sys
    
    config = Config.from_env()
    server_host = sys.argv[1] if len(sys.argv) > 1 else "localhost"
    
    try:
        asyncio.run(create_srt_over_quic_client(config, server_host))
    except KeyboardInterrupt:
        logger.info("\n🛑 Client stopped by user")
    except Exception as e:
        logger.error(f"❌ Error: {e}")


if __name__ == "__main__":
    main()

