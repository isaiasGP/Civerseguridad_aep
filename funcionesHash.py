'''
Author: error: error: git config user.name & please set dead value or install git && error: git config user.email & please set dead value or install git & please set dead value or install git
Date: 2026-09-10 11:19:29
LastEditors: error: error: git config user.name & please set dead value or install git && error: git config user.email & please set dead value or install git & please set dead value or install git
LastEditTime: 2026-09-10 11:39:31
FilePath: \civerseguridad\funcionesHash.py
Description: 这是默认设置,请设置`customMade`, 打开koroFileHeader查看配置 进行设置: https://github.com/OBKoro1/koro1FileHeader/wiki/%E9%85%8D%E7%BD%AE
'''
import hashlib

texto = "prueba de hash"

hash_fijo = hashlib.sha1(texto.encode("UTF-8")).hexdigest()
print("", texto)
print("Hash SHA1:", hash_fijo)
hash_fijo2 = hashlib.sha256(texto.encode("UTF-8")).hexdigest()
print("Hash SHA256:", hash_fijo2)

with open("img.jpg", "rb") as file:
    img = file.read()
    hash_img = hashlib.sha256(img).hexdigest()
    file.close()
    print("Hash de la imagen:", hash_img)