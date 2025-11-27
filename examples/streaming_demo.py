#!/usr/bin/env python3
"""
Streaming Demo Example
Demonstrates how QUIC and SRT can be used for video streaming
"""
import asyncio
import logging
import time
from pathlib import Path

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s [%(levelname)s] %(message)s'
)
logger = logging.getLogger(__name__)


def simulate_video_frame(frame_number: int) -> bytes:
    """
    Simulate a video frame (in real scenario, this would be actual video data)
    
    Args:
        frame_number: Frame sequence number
    
    Returns:
        Simulated frame data
    """
    # In real implementation, this would be actual video frame data
    frame_data = f"FRAME_{frame_number:06d}_DATA".encode()
    # Simulate frame size (typical video frame might be 50-200KB)
    padding = b'X' * 1000  # Simplified
    return frame_data + padding


def simulate_audio_sample(sample_number: int) -> bytes:
    """
    Simulate an audio sample
    
    Args:
        sample_number: Sample sequence number
    
    Returns:
        Simulated audio data
    """
    sample_data = f"AUDIO_{sample_number:06d}".encode()
    padding = b'Y' * 100  # Simplified
    return sample_data + padding


async def quic_streaming_demo():
    """Demonstrate streaming over QUIC"""
    logger.info("=" * 60)
    logger.info("📹 QUIC Streaming Demo")
    logger.info("=" * 60)
    logger.info("")
    logger.info("QUIC advantages for streaming:")
    logger.info("  ✓ Fast connection establishment")
    logger.info("  ✓ Built-in encryption (TLS 1.3)")
    logger.info("  ✓ Multiplexing (multiple streams)")
    logger.info("  ✓ No head-of-line blocking")
    logger.info("")
    
    # Simulate streaming 10 frames
    for i in range(10):
        frame = simulate_video_frame(i)
        logger.info(f"📤 Sending frame {i}: {len(frame)} bytes over QUIC")
        await asyncio.sleep(0.033)  # ~30 FPS
    
    logger.info("✅ QUIC streaming demo completed")


async def srt_streaming_demo():
    """Demonstrate streaming over SRT"""
    logger.info("=" * 60)
    logger.info("📹 SRT Streaming Demo")
    logger.info("=" * 60)
    logger.info("")
    logger.info("SRT advantages for streaming:")
    logger.info("  ✓ Reliable transport (ARQ)")
    logger.info("  ✓ Low latency optimization")
    logger.info("  ✓ Network adaptation")
    logger.info("  ✓ Encryption support")
    logger.info("")
    
    # Simulate streaming with reliability
    for i in range(10):
        frame = simulate_video_frame(i)
        logger.info(f"📤 Sending frame {i}: {len(frame)} bytes over SRT")
        logger.info(f"   ✓ ARQ ensures delivery")
        await asyncio.sleep(0.033)  # ~30 FPS
    
    logger.info("✅ SRT streaming demo completed")


async def srt_over_quic_streaming_demo():
    """Demonstrate streaming with SRT over QUIC"""
    logger.info("=" * 60)
    logger.info("📹 SRT over QUIC Streaming Demo")
    logger.info("=" * 60)
    logger.info("")
    logger.info("Combined advantages:")
    logger.info("  ✓ QUIC's fast handshake")
    logger.info("  ✓ QUIC's built-in encryption")
    logger.info("  ✓ SRT's reliability (ARQ)")
    logger.info("  ✓ SRT's low latency optimization")
    logger.info("")
    
    # Simulate streaming
    for i in range(10):
        frame = simulate_video_frame(i)
        logger.info(f"📤 Sending frame {i}: {len(frame)} bytes")
        logger.info(f"   → Encapsulated in SRT packet")
        logger.info(f"   → Tunneled over QUIC stream")
        await asyncio.sleep(0.033)  # ~30 FPS
    
    logger.info("✅ SRT over QUIC streaming demo completed")


def main():
    """Main entry point"""
    import sys
    
    demo_type = sys.argv[1] if len(sys.argv) > 1 else "all"
    
    try:
        if demo_type == "quic":
            asyncio.run(quic_streaming_demo())
        elif demo_type == "srt":
            asyncio.run(srt_streaming_demo())
        elif demo_type == "srt-over-quic":
            asyncio.run(srt_over_quic_streaming_demo())
        else:
            logger.info("Running all demos...")
            logger.info("")
            asyncio.run(quic_streaming_demo())
            logger.info("")
            asyncio.run(srt_streaming_demo())
            logger.info("")
            asyncio.run(srt_over_quic_streaming_demo())
    
    except KeyboardInterrupt:
        logger.info("\n🛑 Demo stopped by user")


if __name__ == "__main__":
    main()

