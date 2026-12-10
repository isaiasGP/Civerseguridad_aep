import rsa
from cryptography.hazmat.primitives import serialization

def llave_publica():
    with open("llave_publica.pem", "rb") as file:
        # Cargamos el archivo PEM con cryptography
        public_key_crypto = serialization.load_pem_public_key(file.read())
        # Lo convertimos a bytes en formato PKCS1 (el que rsa entiende)
        public_key_pem = public_key_crypto.public_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PublicFormat.PKCS1
        )
        # Ahora sí, cargamos con rsa
        return rsa.PublicKey.load_pkcs1(public_key_pem)

if __name__ == "__main__":
    texto = "hola bb como as estado"
    mensaje_bytes = texto.encode("UTF-8")
    
    # Ciframos
    encryptamiento = rsa.encrypt(mensaje_bytes, llave_publica())
    
    print("Mensaje original:", texto)
    print("Mensaje cifrado (bytes):", encryptamiento)