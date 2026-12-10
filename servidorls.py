'''
Author: error: error: git config user.name & please set dead value or install git && error: git config user.email & please set dead value or install git & please set dead value or install git
Date: 2026-10-02 08:31:04
LastEditors: error: error: git config user.name & please set dead value or install git && error: git config user.email & please set dead value or install git & please set dead value or install git
LastEditTime: 2026-10-09 08:40:44
FilePath: \civerseguridad\servidorls.py
Description: 这是默认设置,请设置`customMade`, 打开koroFileHeader查看配置 进行设置: https://github.com/OBKoro1/koro1FileHeader/wiki/%E9%85%8D%E7%BD%AE
'''
import socket
import ssl

HOST = '127.0.0.1'
PORT = 4000

contexto = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
contexto.load_cert_chain('certificado.crt', 'llave.key')
contexto.minimum_version = ssl.TLSVersion.TLSv1_2   # ← NUEVO
contexto.set_ciphers('DEFAULT@SECLEVEL=0')          # ← NUEVO

with socket.socket() as servidor:
    servidor.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    servidor.bind((HOST, PORT))
    servidor.listen()
    print("Esperando conexión segura del cliente TLS")

    conexion, _ = servidor.accept()

    with contexto.wrap_socket(conexion, server_side=True) as cliente:
        print(conexion.getpeername(), cliente.version())

        with cliente.makefile('rb') as entrada:
            mensaje = entrada.readline().decode('utf-8').removesuffix('\n')
            print("Mensaje del cliente:", mensaje)