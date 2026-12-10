'''
Author: error: error: git config user.name & please set dead value or install git && error: git config user.email & please set dead value or install git & please set dead value or install git
Date: 2026-09-10 10:12:06
LastEditors: error: error: git config user.name & please set dead value or install git && error: git config user.email & please set dead value or install git & please set dead value or install git
LastEditTime: 2026-09-10 10:46:32
FilePath: \civerseguridad\cifradoCimetrico.py
Description: 这是默认设置,请设置`customMade`, 打开koroFileHeader查看配置 进行设置: https://github.com/OBKoro1/koro1FileHeader/wiki/%E9%85%8D%E7%BD%AE
'''
import os
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives import padding

key_aes= os.urandom(32)
padding_aes = padding.ANSIX923(128).padder()
data = "mensaje escriptado"
data2 = data.encode("UTF-8")
Cipher_aes = Cipher(algorithms.AES(key_aes), modes.CBC(os.urandom(16)))
cifrado = Cipher_aes.encryptor()
texcifrado = cifrado.update(padding_aes.update(data2) + padding_aes.finalize()) + cifrado.finalize()
print("mensaje " ,data)
print(texcifrado)

desifrador = Cipher_aes.decryptor()
unpadder = padding.ANSIX923(128).unpadder()
texto_desifrado = unpadder.update(desifrador.update(texcifrado) + desifrador.finalize()) + unpadder.finalize()
print("mensaje desifrado :", texto_desifrado.decode("UTF-8"))