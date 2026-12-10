# 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
from cryptography.hazmat.primitives.ciphers import algorithms

cipher_type = algorithms.AES  # expect: AES | block cipher | |


def build(key: bytes):
    return algorithms.AES(key)  # expect: AES | block cipher | configure |
