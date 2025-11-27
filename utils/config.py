"""
Configuration management for QUIC & SRT project
"""
import os
from dataclasses import dataclass
from typing import Optional


@dataclass
class QUICConfig:
    """QUIC protocol configuration"""
    host: str = "0.0.0.0"
    port: int = 4433
    cert_file: Optional[str] = None
    key_file: Optional[str] = None
    max_streams: int = 100
    idle_timeout: float = 60.0


@dataclass
class SRTConfig:
    """SRT protocol configuration"""
    host: str = "0.0.0.0"
    port: int = 8888
    latency: int = 20  # milliseconds
    passphrase: Optional[str] = None
    pbkeylen: int = 0  # 0 = no encryption, 16/24/32 for AES


@dataclass
class Config:
    """Main configuration"""
    quic: QUICConfig = None
    srt: SRTConfig = None
    
    def __post_init__(self):
        if self.quic is None:
            self.quic = QUICConfig()
        if self.srt is None:
            self.srt = SRTConfig()
    
    @classmethod
    def from_env(cls):
        """Load configuration from environment variables"""
        config = cls()
        
        # QUIC config from env
        config.quic.host = os.getenv("QUIC_HOST", config.quic.host)
        config.quic.port = int(os.getenv("QUIC_PORT", str(config.quic.port)))
        config.quic.cert_file = os.getenv("QUIC_CERT_FILE")
        config.quic.key_file = os.getenv("QUIC_KEY_FILE")
        
        # SRT config from env
        config.srt.host = os.getenv("SRT_HOST", config.srt.host)
        config.srt.port = int(
            os.getenv("SRT_PORT", str(config.srt.port))
        )
        config.srt.latency = int(
            os.getenv("SRT_LATENCY", str(config.srt.latency))
        )
        config.srt.passphrase = os.getenv("SRT_PASSPHRASE")
        
        return config

