## programa para contar frecuencias y descifrar mensajes
import matplotlib.pyplot as plt
from collections import Counter

def leer_archivo(nombre_archivo):
    try:
        with open(nombre_archivo, 'r', encoding='utf-8') as archivo:
            contenido = archivo.read()

            # Limpiar el texto manteniendo espacios para el análisis
            texto_limpio = contenido.lower()
            # Mantener solo letras y espacios
            texto_limpio = ''.join(c for c in texto_limpio if c.isalpha() or c.isspace())

            # Reemplazar vocales acentuadas (opcional)
            texto_limpio = texto_limpio.replace("é", "e")
            texto_limpio = texto_limpio.replace("í", "i")
            texto_limpio = texto_limpio.replace("á", "a")
            texto_limpio = texto_limpio.replace("ó", "o")
            texto_limpio = texto_limpio.replace("ú", "u")

            return texto_limpio
    except FileNotFoundError:
        print(f"Error: No se encontró el archivo {nombre_archivo}")
        return None

def contar_frecuencias_letras(texto):
    """Cuenta la frecuencia de cada letra en el texto"""
    if texto is None:
        return None

    # Filtrar solo letras (sin espacios)
    letras = [c for c in texto if c.isalpha()]
    return dict(Counter(letras))

def contar_frecuencias_palabras(texto):
    """Cuenta la frecuencia de cada palabra en el texto"""
    if texto is None:
        return None

    palabras = texto.split()
    return dict(Counter(palabras))

def grafica_frecuencias(frecuencias, titulo="Frecuencia de caracteres"):
    if frecuencias is None or not frecuencias:
        print("No hay datos para graficar")
        return

    # Ordenar por frecuencia descendente
    items_ordenados = sorted(frecuencias.items(), key=lambda x: x[1], reverse=True)
    caracteres = [item[0] for item in items_ordenados]
    valores = [item[1] for item in items_ordenados]

    plt.figure(figsize=(12, 6))
    plt.bar(caracteres, valores)
    plt.xlabel('Caracteres')
    plt.ylabel('Frecuencia')
    plt.title(titulo)
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

def identificar_moda(frecuencias):
    if frecuencias is None or not frecuencias:
        return None

    max_frecuencia = max(frecuencias.values())
    moda = [letra for letra, frecuencia in frecuencias.items() if frecuencia == max_frecuencia]
    return moda

def obtener_frecuencias_ordenadas(frecuencias):
    """Devuelve las letras ordenadas por frecuencia descendente"""
    if frecuencias is None:
        return []
    return sorted(frecuencias.items(), key=lambda x: x[1], reverse=True)

def descifrar_cesar(texto, desplazamiento):
    """Descifra un texto usando cifrado César con el desplazamiento dado"""
    if texto is None:
        return None

    resultado = []
    for char in texto:
        if char.isalpha():
            # Determinar si es mayúscula o minúscula
            base = ord('A') if char.isupper() else ord('a')
            # Aplicar desplazamiento inverso
            nuevo_char = chr((ord(char) - base - desplazamiento) % 26 + base)
            resultado.append(nuevo_char)
        else:
            resultado.append(char)

    return ''.join(resultado)

def descifrar_por_diferencia_ascii(texto):
    """
    Toma las 3 letras más frecuentes del texto cifrado, las convierte a su
    valor ASCII, y le resta a la más frecuente (la más alta) cada una de
    las siguientes 2 más altas. Cada resta se usa como desplazamiento para
    un intento de descifrado César, dando 2 posibles respuestas.
    """
    if texto is None:
        return None

    frecuencias = contar_frecuencias_letras(texto)
    if not frecuencias:
        print("No se encontraron letras en el texto")
        return None

    letras_ordenadas = [letra for letra, _ in obtener_frecuencias_ordenadas(frecuencias)]

    if len(letras_ordenadas) < 3:
        print("No hay suficientes letras distintas para el análisis")
        return None

    letra1, letra2, letra3 = letras_ordenadas[0], letras_ordenadas[1], letras_ordenadas[2]
    ascii1, ascii2, ascii3 = ord(letra1), ord(letra2), ord(letra3)

    print(f"Letras más frecuentes: '{letra1}' (ASCII {ascii1}), "
          f"'{letra2}' (ASCII {ascii2}), '{letra3}' (ASCII {ascii3})")

    # Restar a la más alta cada una de las siguientes 2 más altas
    desplazamiento1 = (ascii1 - ascii2) % 26
    desplazamiento2 = (ascii1 - ascii3) % 26

    print(f"Diferencia 1 ('{letra1}' - '{letra2}'): {desplazamiento1}")
    print(f"Diferencia 2 ('{letra1}' - '{letra3}'): {desplazamiento2}")

    posibles_descifrados = []
    for desplazamiento in (desplazamiento1, desplazamiento2):
        texto_descifrado = descifrar_cesar(texto, desplazamiento)
        posibles_descifrados.append({
            'desplazamiento': desplazamiento,
            'texto': texto_descifrado[:200] + "..." if len(texto_descifrado) > 200 else texto_descifrado
        })

    return posibles_descifrados

def calcular_llaves_candidatas(letras_moda):
    """
    A partir de la(s) letra(s) moda del texto cifrado, calcula las llaves
    candidatas suponiendo que esa letra corresponde a alguna de las letras
    más frecuentes del español ('e' o 'a').
    """
    letras_frecuentes_espanol = ["e", "a"]
    llaves_candidatas = set()

    for letra_moda in letras_moda:
        letra_moda = letra_moda.lower()
        for letra_original in letras_frecuentes_espanol:
            llave = (ord(letra_moda) - ord(letra_original)) % 26
            llaves_candidatas.add(llave)

    return sorted(llaves_candidatas)

def descifrar_con_llaves_encontradas(texto_original, llaves):
    """
    Descifra el TEXTO COMPLETO (sin recortar) con cada una de las llaves
    candidatas y lo imprime, tal como en el script de referencia.
    texto_original debe conservar mayúsculas/minúsculas y puntuación,
    a diferencia del texto_limpio usado para el análisis de frecuencias.
    """
    if texto_original is None or not llaves:
        print("No hay texto o llaves para descifrar")
        return

    resultados = {}
    for llave in llaves:
        texto_descifrado = descifrar_cesar(texto_original, llave)
        resultados[llave] = texto_descifrado
        print(f"\n--- Llave {llave} ---")
        print(texto_descifrado)

    return resultados

def main():
    nombre_archivo = input("Ingrese el nombre del archivo de texto cifrado: ")

    # Leemos el texto original completo (con mayúsculas/minúsculas y signos)
    # para poder descifrarlo tal cual al final.
    try:
        with open(nombre_archivo, 'r', encoding='utf-8') as archivo:
            texto_original = archivo.read()
    except FileNotFoundError:
        print(f"Error: No se encontró el archivo {nombre_archivo}")
        return

    texto_cifrado = leer_archivo(nombre_archivo)

    if texto_cifrado is None:
        return

    print("\n=== ANÁLISIS DE FRECUENCIAS ===")

    # 1. Análisis de frecuencia de letras
    frecuencias = contar_frecuencias_letras(texto_cifrado)

    moda = None
    if frecuencias:
        print("\nFrecuencias de letras:")
        for letra, freq in obtener_frecuencias_ordenadas(frecuencias)[:15]:
            print(f"  '{letra}': {freq} veces")

        moda = identificar_moda(frecuencias)
        print(f"\nLetra más frecuente: {moda}")

        # Graficar frecuencias
        grafica_frecuencias(frecuencias, "Frecuencia de letras en texto cifrado")

    # 2. Intentar descifrar usando la diferencia ASCII entre las 3 letras más frecuentes
    print("\nINTENTANDO DESCIFRAR (diferencia ASCII) ")

    posibles = descifrar_por_diferencia_ascii(texto_cifrado)

    if posibles:
        print("\n2 posibles descifrados:")
        for i, intento in enumerate(posibles, 1):
            print(f"\nOpción {i}:")
            print(f"  Desplazamiento: {intento['desplazamiento']}")
            print(f"  Texto descifrado (primeros 200 caracteres):")
            print(f"  {intento['texto']}")

    # 3. Descifrar con las llaves candidatas obtenidas a partir de la moda
    #    (comparando la letra más frecuente del cifrado contra 'e' y 'a')
    if moda:
        print("\n DESCIFRANDO CON LAS LLAVES ENCONTRADAS (moda vs 'e'/'a') ")
        llaves = calcular_llaves_candidatas(moda)
        print(f"Llave(s) candidata(s) (en vez de las 26 posibles): {llaves}")
        descifrar_con_llaves_encontradas(texto_original, llaves)


if __name__ == "__main__":
    main()