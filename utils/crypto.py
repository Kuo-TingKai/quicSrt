"""
Cryptography utilities for QUIC & SRT project
"""
import os
import ipaddress
from cryptography import x509
from cryptography.x509.oid import NameOID
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import rsa
from datetime import datetime, timedelta


def generate_self_signed_cert(cert_path: str, key_path: str):
    """
    Generate a self-signed certificate for QUIC/TLS
    
    Args:
        cert_path: Path to save the certificate
        key_path: Path to save the private key
    """
    # Generate private key
    private_key = rsa.generate_private_key(
        public_exponent=65537,
        key_size=2048,
    )
    
    # Create certificate
    subject = issuer = x509.Name([
        x509.NameAttribute(NameOID.COUNTRY_NAME, "TW"),
        x509.NameAttribute(NameOID.STATE_OR_PROVINCE_NAME, "Taiwan"),
        x509.NameAttribute(NameOID.LOCALITY_NAME, "Taipei"),
        x509.NameAttribute(NameOID.ORGANIZATION_NAME, "QUIC-SRT Demo"),
        x509.NameAttribute(NameOID.COMMON_NAME, "localhost"),
    ])
    
    cert = x509.CertificateBuilder().subject_name(
        subject
    ).issuer_name(
        issuer
    ).public_key(
        private_key.public_key()
    ).serial_number(
        x509.random_serial_number()
    ).not_valid_before(
        datetime.utcnow()
    ).not_valid_after(
        datetime.utcnow() + timedelta(days=365)
    ).add_extension(
        x509.SubjectAlternativeName([
            x509.DNSName("localhost"),
            x509.IPAddress(ipaddress.IPv4Address("127.0.0.1")),
        ]),
        critical=False,
    ).sign(private_key, hashes.SHA256())
    
    # Write certificate
    with open(cert_path, "wb") as f:
        f.write(cert.public_bytes(serialization.Encoding.PEM))
    
    # Write private key
    with open(key_path, "wb") as f:
        f.write(private_key.private_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PrivateFormat.PKCS8,
            encryption_algorithm=serialization.NoEncryption()
        ))
    
    print(f"✓ Generated certificate: {cert_path}")
    print(f"✓ Generated private key: {key_path}")


def ensure_certificates_exist(cert_path: str = "certs/cert.pem", 
                              key_path: str = "certs/key.pem"):
    """
    Ensure certificate files exist, generate if not
    
    Args:
        cert_path: Path to certificate file
        key_path: Path to private key file
    
    Returns:
        Tuple of (cert_path, key_path)
    """
    os.makedirs(os.path.dirname(cert_path), exist_ok=True)
    
    if not os.path.exists(cert_path) or not os.path.exists(key_path):
        print("Generating self-signed certificate...")
        generate_self_signed_cert(cert_path, key_path)
    
    return cert_path, key_path

