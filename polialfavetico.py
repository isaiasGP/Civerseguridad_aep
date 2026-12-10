'''
Author: error: error: git config user.name & please set dead value or install git && error: git config user.email & please set dead value or install git & please set dead value or install git
Date: 2026-08-27 11:36:15
LastEditors: error: error: git config user.name & please set dead value or install git && error: git config user.email & please set dead value or install git & please set dead value or install git
LastEditTime: 2026-08-28 08:52:59
FilePath: \civerseguridad\polialfavetico.py
Description: 这是默认设置,请设置`customMade`, 打开koroFileHeader查看配置 进行设置: https://github.com/OBKoro1/koro1FileHeader/wiki/%E9%85%8D%E7%BD%AE
'''


def encriptar(texto, clave):
    resultado = ""
    clave_repetida = (clave * (len(texto) // len(clave) + 1))[:len(texto)]

    for i in range(len(texto)):
        if texto[i].isalpha():
            desplazamiento = ord(clave_repetida[i].lower()) - ord('a')
            if texto[i].isupper():
                resultado += chr((ord(texto[i]) - ord('A') + desplazamiento) % 26 + ord('A'))
            else:
                resultado += chr((ord(texto[i]) - ord('a') + desplazamiento) % 26 + ord('a'))
        else:
            resultado += texto[i]
    
    return resultado


def desencriptar(texto, clave):
    resultado = ""
    clave_repetida = (clave * (len(texto) // len(clave) + 1))[:len(texto)]

    for i in range(len(texto)):
        if texto[i].isalpha():
            desplazamiento = ord(clave_repetida[i].lower()) - ord('a')
            if texto[i].isupper():
                # RESTAMOS el desplazamiento para desencriptar
                resultado += chr((ord(texto[i]) - ord('A') - desplazamiento) % 26 + ord('A'))
            else:
                # RESTAMOS el desplazamiento para desencriptar
                resultado += chr((ord(texto[i]) - ord('a') - desplazamiento) % 26 + ord('a'))
        else:
            resultado += texto[i]
    
    return resultado




def main():
    print("Que deseas hacer?")
    
    while True:
        print("\n1. Cifrar palabra")
        print("2. Descifrar palabra")
        
        
        opcion = input("Elige una opción (1 o 2): ")
        
        if opcion == "1":
            mensaje = input("Dame el mensaje: ")
            clave = input("Clave: ")
            mensaje_encriptado = encriptar(mensaje, clave)
            print(mensaje_encriptado)
                
        elif opcion == "2":
            mensaje = input("Escribe la palabra cifrada: ")
            clave = input("Escribe la palabra clave: ")
            mensaje_desencriptado = desencriptar(mensaje, clave)
            print(mensaje_desencriptado)
            break
        
        else:
            print("Opción no válida, intenta de nuevo.")

if __name__ == '__main__':
    main()