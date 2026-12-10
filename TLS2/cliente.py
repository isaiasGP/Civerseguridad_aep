import socket
import ssl


HOST = '127.0.0.1'
PORT = 4000


contexto = ssl.create_default_context(
    ssl.Purpose.SERVER_AUTH,
    cafile='certificado.crt'
)
contexto.minimum_version = ssl.TLSVersion.TLSv1_2
contexto.set_ciphers('DEFAULT@SECLEVEL=0')

try:
    with socket.create_connection((HOST, PORT), timeout=10) as conexion:
        with contexto.wrap_socket(
            conexion,
            server_hostname='localhost'  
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