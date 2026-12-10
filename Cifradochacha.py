'''
Author: error: error: git config user.name & please set dead value or install git && error: git config user.email & please set dead value or install git & please set dead value or install git
Date: 2026-09-08 15:21:09
LastEditors: error: error: git config user.name & please set dead value or install git && error: git config user.email & please set dead value or install git & please set dead value or install git
LastEditTime: 2026-12-09 12:54:23
FilePath: \civerseguridad\Cifradochacha.py
Description: 这是默认设置,请设置`customMade`, 打开koroFileHeader查看配置 进行设置: https://github.com/OBKoro1/koro1FileHeader/wiki/%E9%85%8D%E7%BD%AE
'''
import os
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

# Generación de llaves
key_chah = os.urandom(32)  
nonce_chah = os.urandom(16)

# Mensaje original (SIN la 'b' al inicio)
data = "Mensaje secreto para cifrar con ChaCha20"
data2 = data.encode("UTF-8") # Ahora sí funciona

# Cifrado
cipher_chacha = Cipher(algorithms.ChaCha20(key_chah, nonce_chah), mode=None)
encriptador_chacha = cipher_chacha.encryptor()
cifrado_chacha = encriptador_chacha.update(data2) + encriptador_chacha.finalize()

# Descifrado
descifrador_chacha = Cipher(algorithms.ChaCha20(key_chah, nonce_chah), mode=None).decryptor()
desifrado_chacha = descifrador_chacha.update(cifrado_chacha) + descifrador_chacha.finalize()

# Impresión de resultados
print("Mensaje original:", data)
print("Clave (hex):", key_chah.hex()) 
print("Nonce (hex):", nonce_chah.hex())
print("Mensaje cifrado (bytes):", cifrado_chacha)

print("\nDesifrado:")
print(desifrado_chacha.decode("UTF-8"))