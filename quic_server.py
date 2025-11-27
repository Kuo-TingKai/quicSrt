#!/usr/bin/env python3
"""
QUIC Server Implementation
Demonstrates QUIC protocol features:
- Fast handshake
- Built-in encryption (TLS 1.3)
- Multiplexing
- Head-of-line blocking elimination
"""
import asyncio
import logging
from aioquic.asyncio import serve
from aioquic.quic.configuration import QuicConfiguration
from aioquic.h3.connection import H3_ALPN, H3Connection
from aioquic.h3.events import HeadersReceived, DataReceived
from utils.crypto import ensure_certificates_exist
from utils.config import Config

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s [%(levelname)s] %(message)s'
)
logger = logging.getLogger(__name__)


class QUICServerProtocol:
    """QUIC Server Protocol Handler"""
    
    def __init__(self, quic, http):
        self.quic = quic
        self.http = http
    
    def quic_event_received(self, event):
        """Handle QUIC events"""
        # Pass events to HTTP/3 layer
        for h3_event in self.http.handle_event(event):
            self.http_event_received(h3_event)
    
    def http_event_received(self, event):
        """Handle HTTP/3 events"""
        if isinstance(event, HeadersReceived):
            self.handle_request(event.stream_id, event.headers, b'')
        elif isinstance(event, DataReceived):
            self.handle_request(event.stream_id, None, event.data)
    
    def handle_request(self, stream_id, headers, data):
        """Handle incoming HTTP/3 request"""
        if headers:
            # Extract request path
            path = None
            method = None
            for name, value in headers:
                if name == b':path':
                    path = value.decode()
                elif name == b':method':
                    method = value.decode()
            
            logger.info(f"📥 Received {method} request: {path}")
            
            # Prepare response
            response_headers = [
                (b':status', b'200'),
                (b'content-type', b'text/plain; charset=utf-8'),
            ]
            
            # Send response based on path
            if path == '/':
                body = b'QUIC Server is running!\n'
                body += b'Features:\n'
                body += b'- Fast handshake\n'
                body += b'- Built-in TLS 1.3 encryption\n'
                body += b'- Multiplexing support\n'
                body += b'- No head-of-line blocking\n'
            elif path == '/stream':
                body = b'Streaming data over QUIC...\n'
                # Simulate streaming
                for i in range(5):
                    body += f'Chunk {i+1}\n'.encode()
            else:
                body = b'Not Found\n'
                response_headers[0] = (b':status', b'404')
            
            self.http.send_headers(stream_id, response_headers)
            self.http.send_data(stream_id, body, end_stream=True)
        
        if data:
            logger.info(f"📦 Received data: {len(data)} bytes")


async def create_quic_server(config: Config):
    """Create and start QUIC server"""
    # Ensure certificates exist
    cert_path, key_path = ensure_certificates_exist()
    
    # Configure QUIC
    quic_config = QuicConfiguration(
        is_client=False,
        alpn_protocols=H3_ALPN,
    )
    quic_config.load_cert_chain(cert_path, key_path)
    
    # Create server
    async def create_protocol(*args):
        quic = args[0]
        http = H3Connection(quic)
        return QUICServerProtocol(quic, http)
    
    logger.info(
        f"🚀 Starting QUIC server on {config.quic.host}:"
        f"{config.quic.port}"
    )
    logger.info(f"📜 Certificate: {cert_path}")
    logger.info(f"🔑 Private key: {key_path}")
    
    await serve(
        config.quic.host,
        config.quic.port,
        configuration=quic_config,
        create_protocol=create_protocol,
    )
    
    logger.info("✅ QUIC server is running. Press Ctrl+C to stop.")


def main():
    """Main entry point"""
    config = Config.from_env()
    
    try:
        asyncio.run(create_quic_server(config))
    except KeyboardInterrupt:
        logger.info("\n🛑 Server stopped by user")


if __name__ == "__main__":
    main()

