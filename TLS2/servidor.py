import socket
import ssl

HOST = '0.0.0.0'   
PORT = 4000

contexto = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
contexto.load_cert_chain(certfile='certificado.crt', keyfile='clave.key')
contexto.minimum_version = ssl.TLSVersion.TLSv1_2
contexto.set_ciphers('DEFAULT@SECLEVEL=0')

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
    sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    sock.bind((HOST, PORT))
    sock.listen(5)
    print(f'Servidor TLS escuchando en {HOST}:{PORT}')
    print('Presiona Ctrl + C para detener el servidor.\n')

    while True:                                  # ← bucle infinito
        try:
            conexion, direccion = sock.accept()  # acepta la siguiente conexión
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
       