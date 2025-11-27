#!/usr/bin/env python3
"""
QUIC Client Implementation
Demonstrates QUIC protocol client features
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


class QUICClientProtocol:
    """QUIC Client Protocol Handler"""
    
    def __init__(self, quic, http, server_host, server_port):
        self.quic = quic
        self.http = http
        self.server_host = server_host
        self.server_port = server_port
        self.stream_id = None
        self.response_received = asyncio.Event()
        self.response_data = []
    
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
            logger.info(f"📦 Received data: {len(data)} bytes")
            self.response_data.append(data)
            if event.stream_ended:
                self.response_received.set()
    
    async def send_request(self, path: str = "/"):
        """Send HTTP/3 request"""
        # Open stream
        self.stream_id = self.quic.get_next_available_stream_id()
        
        # Prepare headers
        authority = f'{self.server_host}:{self.server_port}'.encode()
        headers = [
            (b':method', b'GET'),
            (b':scheme', b'https'),
            (b':authority', authority),
            (b':path', path.encode()),
        ]
        
        logger.info(f"📤 Sending GET request to {path}")
        self.http.send_headers(self.stream_id, headers)
        self.http.send_data(self.stream_id, b'', end_stream=True)
        
        # Wait for response
        await self.response_received.wait()
        
        # Combine response data
        response = b''.join(self.response_data)
        return response.decode('utf-8')


async def create_quic_client(config: Config, server_host: str = "localhost"):
    """Create and connect QUIC client"""
    # Configure QUIC
    quic_config = QuicConfiguration(
        is_client=True,
        alpn_protocols=H3_ALPN,
    )
    # Allow self-signed certificates for demo
    quic_config.verify_mode = 0  # Disable verification for demo
    
    logger.info(
        f"🔌 Connecting to QUIC server at "
        f"{server_host}:{config.quic.port}"
    )
    
    async with connect(
        server_host,
        config.quic.port,
        configuration=quic_config,
    ) as connection:
        http = H3Connection(connection._quic)
        protocol = QUICClientProtocol(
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
        
        # Send requests
        try:
            # Request root path
            logger.info("📤 Sending first request...")
            response = await asyncio.wait_for(
                protocol.send_request("/"),
                timeout=10.0
            )
            logger.info("📄 Response:")
            print(response)
            
            # Request stream path
            protocol.response_received.clear()
            protocol.response_data = []
            logger.info("📤 Sending second request...")
            response = await asyncio.wait_for(
                protocol.send_request("/stream"),
                timeout=10.0
            )
            logger.info("📄 Stream Response:")
            print(response)
            
        except asyncio.TimeoutError:
            logger.error("❌ Request timeout - server may not be responding")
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
        asyncio.run(create_quic_client(config, server_host))
    except KeyboardInterrupt:
        logger.info("\n🛑 Client stopped by user")
    except Exception as e:
        logger.error(f"❌ Error: {e}")


if __name__ == "__main__":
    main()

