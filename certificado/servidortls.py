'''
Author: error: error: git config user.name & please set dead value or install git && error: git config user.email & please set dead value or install git & please set dead value or install git
Date: 2026-10-14 14:41:56
LastEditors: error: error: git config user.name & please set dead value or install git && error: git config user.email & please set dead value or install git & please set dead value or install git
LastEditTime: 2026-10-14 15:05:41
FilePath: \civerseguridad\certificado\servidortls.py
Description: 这是默认设置,请设置`customMade`, 打开koroFileHeader查看配置 进行设置: https://github.com/OBKoro1/koro1FileHeader/wiki/%E9%85%8D%E7%BD%AE
'''
import os
os.environ['SSLKEYLOGFILE'] = 'claves.log'

import socket
import ssl

HOST = '0.0.0.0'
PORT = 4000

contexto = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
contexto.load_cert_chain(certfile='certificado.pem', keyfile='private.pem')
contexto.minimum_version = ssl.TLSVersion.TLSv1_2
contexto.set_ciphers('DEFAULT@SECLEVEL=0')

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
    sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    sock.bind((HOST, PORT))
    sock.listen(5)
    print(f'Servidor TLS escuchando en {HOST}:{PORT}')
    print('Presiona Ctrl + C para detener el servidor.\n')

    while True:
        try:
            conexion, direccion = sock.accept()
            with contexto.wrap_socket(conexion, server_side=True) as conexion_tls:
                print(f'--- Nueva conexión TLS desde {direccion} ---')
                print(f'Versión TLS: {conexion_tls.version()}')
                print(f'Cifrado: {conexion_tls.cipher()}')

                datos = conexion_tls.recv(1024)
                print(f'Mensaje recibido: {datos.decode("utf-8")}')

                conexion_tls.sendall(b'Mensaje recibido por el servidor TLS')
                print('Respuesta enviada.\n')

        except KeyboardInterrupt:
            print('\nServidor detenido por el usuario.')
            break
        except Exception as e:
            print(f'Error en conexión: {e}')