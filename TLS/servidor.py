'''
Author: error: error: git config user.name & please set dead value or install git && error: git config user.email & please set dead value or install git & please set dead value or install git
Date: 2026-10-01 11:03:16
LastEditors: error: error: git config user.name & please set dead value or install git && error: git config user.email & please set dead value or install git & please set dead value or install git
LastEditTime: 2026-10-09 09:04:08
FilePath: \civerseguridad\TLS\servidor.py
Description: 这是默认设置,请设置`customMade`, 打开koroFileHeader查看配置 进行设置: https://github.com/OBKoro1/koro1FileHeader/wiki/%E9%85%8D%E7%BD%AE
'''
import socket
HOST= '192.162.0.2'
PUERTO= 4000


def main():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as servidor:
        servidor.bind((HOST, PUERTO))
        servidor.listen()
        print(f"Servidor escucando en {HOST}:{PUERTO}")
        conexion, direccion = servidor.accept()
        with conexion:
            conexion.settimeout(10)
            print(f"Conexión establecida desde {direccion}")
            with conexion.makefile('rb') as ingreso:
                linea = ingreso.readline().decode('utf-8').strip('n')
                print(f"Recibido: {linea}")

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"Error: {e}")