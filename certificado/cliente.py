'''
Author: error: error: git config user.name & please set dead value or install git && error: git config user.email & please set dead value or install git & please set dead value or install git
Date: 2026-10-14 14:42:07
LastEditors: error: error: git config user.name & please set dead value or install git && error: git config user.email & please set dead value or install git & please set dead value or install git
LastEditTime: 2026-10-14 15:23:23
FilePath: \civerseguridad\certificado\cliente.py
Description: 这是默认设置,请设置`customMade`, 打开koroFileHeader查看配置 进行设置: https://github.com/OBKoro1/koro1FileHeader/wiki/%E9%85%8D%E7%BD%AE
'''
import os
os.environ['SSLKEYLOGFILE'] = 'claves_cliente.log'

import socket
import ssl

HOST = '127.0.0.1'      # ← en local; para compañeros, la IP del servidor
PORT = 7654

contexto = ssl.create_default_context(
    ssl.Purpose.SERVER_AUTH,
    cafile='certificado.pem'
)
contexto.minimum_version = ssl.TLSVersion.TLSv1_2
contexto.set_ciphers('DEFAULT@SECLEVEL=0')

try:
    with socket.create_connection((HOST, PORT), timeout=10) as conexion:
        with contexto.wrap_socket(
            conexion,
            server_hostname='seguridad.com'
        ) as cliente:
            print('Conexión realizada con servidor TLS')
            print('Versión TLS:', cliente.version())
            print('Cifrado:', cliente.cipher())

            mensaje = input('Ingrese un mensaje para enviar al servidor: ')
            cliente.sendall(mensaje.encode('utf-8'))
            print('Mensaje enviado al servidor TLS')

            respuesta = cliente.recv(1024)
            print(f'Respuesta del servidor: {respuesta.decode("utf-8")}')

except Exception as e:
    print(f'Error: {e}')