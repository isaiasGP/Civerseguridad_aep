'''
Author: error: error: git config user.name & please set dead value or install git && error: git config user.email & please set dead value or install git & please set dead value or install git
Date: 2026-10-01 11:25:00
LastEditors: error: error: git config user.name & please set dead value or install git && error: git config user.email & please set dead value or install git & please set dead value or install git
LastEditTime: 2026-10-07 15:16:22
FilePath: \civerseguridad\TLS\cliente.py
Description: 这是默认设置,请设置`customMade`, 打开koroFileHeader查看配置 进行设置: https://github.com/OBKoro1/koro1FileHeader/wiki/%E9%85%8D%E7%BD%AE
'''
import socket
HOST= '10.239.182.248'
PUERTO= 4000

def main():
    mensaje=input("Ingrese un mensaje para enviar al servidor:")
    with socket.create_connection((HOST, PUERTO), timeout=10) as cliente:
        cliente.sendall((mensaje + '\n').encode('utf-8'))
        print(f"Mensaje enviado al servidor {mensaje}")
    

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"Error {e}")