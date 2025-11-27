#!/usr/bin/env python3
"""
Main entry point for QUIC & SRT demonstration project
Provides unified interface to run different protocol modes
"""
import asyncio
import sys
import logging
import click
from utils.config import Config

# Import protocol implementations
from quic_server import create_quic_server
from quic_client import create_quic_client
from srt_server import SRTServer
from srt_client import SRTClient
from srt_over_quic_server import create_srt_over_quic_server
from srt_over_quic_client import create_srt_over_quic_client

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s [%(levelname)s] %(message)s'
)
logger = logging.getLogger(__name__)


@click.command()
@click.option('--mode', 
              type=click.Choice(['quic', 'srt', 'srt-over-quic'], case_sensitive=False),
              required=True,
              help='Protocol mode to run')
@click.option('--role',
              type=click.Choice(['server', 'client'], case_sensitive=False),
              required=True,
              help='Role: server or client')
@click.option('--host',
              default='localhost',
              help='Server host (for client) or bind address (for server)')
@click.option('--port',
              type=int,
              help='Port number (overrides default)')
def main(mode, role, host, port):
    """
    QUIC & SRT Demonstration Project
    
    Run different protocol modes:
    
    \b
    Examples:
        # Run QUIC server
        python main.py --mode quic --role server
        
        # Run QUIC client
        python main.py --mode quic --role client --host localhost
        
        # Run SRT server
        python main.py --mode srt --role server
        
        # Run SRT client
        python main.py --mode srt --role client
        
        # Run SRT over QUIC server
        python main.py --mode srt-over-quic --role server
        
        # Run SRT over QUIC client
        python main.py --mode srt-over-quic --role client
    """
    config = Config.from_env()
    
    # Override port if specified
    if port:
        if mode.lower() == 'quic' or mode.lower() == 'srt-over-quic':
            config.quic.port = port
        elif mode.lower() == 'srt':
            config.srt.port = port
    
    # Override host if specified
    if role.lower() == 'server':
        if mode.lower() == 'quic' or mode.lower() == 'srt-over-quic':
            config.quic.host = host
        elif mode.lower() == 'srt':
            config.srt.host = host
    
    try:
        if mode.lower() == 'quic':
            if role.lower() == 'server':
                logger.info("🚀 Starting QUIC Server...")
                asyncio.run(create_quic_server(config))
            else:
                logger.info("🔌 Starting QUIC Client...")
                asyncio.run(create_quic_client(config, host))
        
        elif mode.lower() == 'srt':
            if role.lower() == 'server':
                logger.info("🚀 Starting SRT Server...")
                server = SRTServer(config)
                server.start()
            else:
                logger.info("🔌 Starting SRT Client...")
                client = SRTClient(config, host)
                if client.connect():
                    # Send test data
                    test_messages = [
                        b"Hello from SRT client!",
                        b"Testing reliable transport",
                        b"Low latency streaming",
                    ]
                    for msg in test_messages:
                        client.send_data(msg)
                        import time
                        time.sleep(0.5)
                        response = client.receive_data()
                        if response:
                            logger.info(f"Response: {response.decode('utf-8', errors='ignore')}")
                    client.close()
        
        elif mode.lower() == 'srt-over-quic':
            if role.lower() == 'server':
                logger.info("🚀 Starting SRT over QUIC Server...")
                asyncio.run(create_srt_over_quic_server(config))
            else:
                logger.info("🔌 Starting SRT over QUIC Client...")
                asyncio.run(create_srt_over_quic_client(config, host))
    
    except KeyboardInterrupt:
        logger.info("\n🛑 Stopped by user")
    except Exception as e:
        logger.error(f"❌ Error: {e}", exc_info=True)
        sys.exit(1)


if __name__ == "__main__":
    main()

