'''
Author: error: error: git config user.name & please set dead value or install git && error: git config user.email & please set dead value or install git & please set dead value or install git
Date: 2026-10-09 08:38:47
LastEditors: error: error: git config user.name & please set dead value or install git && error: git config user.email & please set dead value or install git & please set dead value or install git
LastEditTime: 2026-10-09 09:08:52
FilePath: \civerseguridad\cliente.py
Description: 这是默认设置,请设置`customMade`, 打开koroFileHeader查看配置 进行设置: https://github.com/OBKoro1/koro1FileHeader/wiki/%E9%85%8D%E7%BD%AE
'''
import socket
import ssl

HOST = '127.0.0.1'
PORT = 4000

contexto = ssl.create_default_context(
    ssl.Purpose.SERVER_AUTH,
    cafile='certificado.crt'
)
contexto.minimum_version = ssl.TLSVersion.TLSv1_2    # ← NUEVO
contexto.set_ciphers('DEFAULT@SECLEVEL=0')           # ← NUEVO

try:
    with socket.create_connection((HOST, PORT)) as conexion:
        with contexto.wrap_socket(
            conexion, server_hostname='localhost'    # ← 'localhost', NO la IP
        ) as cliente:
            print('Conexión realizada con servidor TLS')
            print('Versión TLS:', cliente.version())
            mensaje = 'conexion segura ---'
            cliente.sendall(mensaje.encode('utf-8'))
            print('Mensaje enviado al servidor TLS')
except Exception as e:
    print(f'Error: {e}')