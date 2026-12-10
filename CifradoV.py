'''
Author: error: error: git config user.name & please set dead value or install git && error: git config user.email & please set dead value or install git & please set dead value or install git
Date: 2026-08-23 16:46:25
LastEditors: error: error: git config user.name & please set dead value or install git && error: git config user.email & please set dead value or install git & please set dead value or install git
LastEditTime: 2026-08-23 16:46:50
FilePath: \civerseguridad\CifradoV.py
Description: 这是默认设置,请设置`customMade`, 打开koroFileHeader查看配置 进行设置: https://github.com/OBKoro1/koro1FileHeader/wiki/%E9%85%8D%E7%BD%AE
'''
# --- Definición del alfabeto (A=0, B=1, ..., Ñ=14, ..., Z=26) ---
ALFABETO = "ABCDEFGHIJKLMNÑOPQRSTUVWXYZ"

def cifrar(mensaje, clave):
    mensaje = mensaje.upper()
    clave = clave.upper()
    resultado = ""
    
    # Repetimos la clave las veces necesarias para cubrir el mensaje
    clave_extendida = (clave * (len(mensaje) // len(clave) + 1))[:len(mensaje)]
    
    for i in range(len(mensaje)):
        letra_mensaje = mensaje[i]
        letra_clave = clave_extendida[i]
        
        # Si no es una letra del alfabeto (ej. espacio o número), la dejamos igual
        if letra_mensaje not in ALFABETO:
            resultado += letra_mensaje
            continue
            
        # Obtenemos los índices numéricos
        indice_mensaje = ALFABETO.index(letra_mensaje)
        indice_clave = ALFABETO.index(letra_clave)
        
        # Fórmula: (M + K) mod 27
        indice_cifrado = (indice_mensaje + indice_clave) % 27
        
        resultado += ALFABETO[indice_cifrado]
        
    return resultado

def descifrar(mensaje_cifrado, clave):
    mensaje_cifrado = mensaje_cifrado.upper()
    clave = clave.upper()
    resultado = ""
    
    clave_extendida = (clave * (len(mensaje_cifrado) // len(clave) + 1))[:len(mensaje_cifrado)]
    
    for i in range(len(mensaje_cifrado)):
        letra_cifrada = mensaje_cifrado[i]
        letra_clave = clave_extendida[i]
        
        if letra_cifrada not in ALFABETO:
            resultado += letra_cifrada
            continue
            
        indice_cifrado = ALFABETO.index(letra_cifrada)
        indice_clave = ALFABETO.index(letra_clave)
        
        # Fórmula: (C - K) mod 27 (manejamos negativos sumando 27)
        indice_descifrado = (indice_cifrado - indice_clave) % 27
        
        resultado += ALFABETO[indice_descifrado]
        
    return resultado

# --- Menú para probar ---
def main():
    print("=== Cifrado y Descifrado (Vigenère Matemático) ===")
    while True:
        print("\n1. Cifrar palabra")
        print("2. Descifrar palabra")
        print("3. Salir")
        opcion = input("Elige una opción (1, 2 o 3): ")
        
        if opcion == "1":
            mensaje = input("Escribe la palabra a cifrar: ")
            clave = input("Escribe la palabra clave: ")
            resultado = cifrar(mensaje, clave)
            print(f"🔐 Resultado cifrado: {resultado}")
            
        elif opcion == "2":
            mensaje = input("Escribe la palabra cifrada: ")
            clave = input("Escribe la palabra clave: ")
            resultado = descifrar(mensaje, clave)
            print(f"🔓 Resultado descifrado: {resultado}")
            
        elif opcion == "3":
            print("¡Hasta luego!")
            break
        else:
            print("Opción no válida, intenta de nuevo.")

if __name__ == "__main__":
    main()