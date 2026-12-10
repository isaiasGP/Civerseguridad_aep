'''
Author: error: error: git config user.name & please set dead value or install git && error: git config user.email & please set dead value or install git & please set dead value or install git
Date: 2026-10-14 14:11:42
LastEditors: error: error: git config user.name & please set dead value or install git && error: git config user.email & please set dead value or install git & please set dead value or install git
LastEditTime: 2026-10-14 14:42:22
FilePath: \civerseguridad\certificado\certificado.py
Description: 这是默认设置,请设置`customMade`, 打开koroFileHeader查看配置 进行设置: https://github.com/OBKoro1/koro1FileHeader/wiki/%E9%85%8D%E7%BD%AE
'''
from cryptography.hazmat.primitives.asymmetric import rsa
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives import hashes
import datetime
from cryptography.x509.oid import NameOID
from cryptography import x509


def gen_llaves_privada():
    private_key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    with open("private.pem", "wb") as f:
        f.write(private_key.private_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PrivateFormat.PKCS8,
            encryption_algorithm=serialization.NoEncryption()
        ))
    return private_key


def gen_llave_publica(private_key):
    public_key = private_key.public_key()
    with open("public.pem", "wb") as f:
        f.write(public_key.public_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PublicFormat.SubjectPublicKeyInfo
        ))
    return public_key


def gen_certificado(public_key, private_key):

    subject = issuer = x509.Name([
        x509.NameAttribute(NameOID.COUNTRY_NAME, "MX"),
        x509.NameAttribute(NameOID.STATE_OR_PROVINCE_NAME, "Puebla"),
        x509.NameAttribute(NameOID.LOCALITY_NAME, "Zacapoaxla"),
        x509.NameAttribute(NameOID.ORGANIZATION_NAME, "Sistemas en Seguridad"),
        x509.NameAttribute(NameOID.COMMON_NAME, "seguridad.com"),
    ])

    cert = x509.CertificateBuilder().subject_name(
        subject
    ).issuer_name(
        issuer
    ).public_key(
        public_key
    ).serial_number(
        x509.random_serial_number()
    ).not_valid_before(
        datetime.datetime.utcnow()
    ).not_valid_after(
        datetime.datetime.utcnow() + datetime.timedelta(days=365)
    ).sign(private_key, hashes.SHA256())

    with open("certificado.pem", "wb") as f:
        f.write(cert.public_bytes(serialization.Encoding.PEM))


private_key = gen_llaves_privada()
public_key = gen_llave_publica(private_key)
gen_certificado(public_key, private_key)