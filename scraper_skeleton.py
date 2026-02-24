"""
╔═══════════════════════════════════════════════════════════════════════════════╗
║                    PRÁCTICA: WEB SCRAPING CON BEAUTIFULSOUP                   ║
║                                                                               ║
║  Objetivo: Extraer información de libros de https://books.toscrape.com        ║
║  Datos a extraer: título, precio, rating y disponibilidad                     ║
║                                                                               ║
║  Instrucciones:                                                               ║
║  1. Lee el README.md antes de empezar                                         ║
║  2. Completa los TODOs en orden (1 → 5)                                       ║
║  3. Ejecuta el script para verificar cada paso                                ║
║  4. El resultado final se guardará en output/libros.json                      ║
╚═══════════════════════════════════════════════════════════════════════════════╝
"""

# ============================================================================
# IMPORTS - Ya están incluidos, no necesitas añadir nada aquí
# ============================================================================
import requests                      # Para hacer peticiones HTTP
from bs4 import BeautifulSoup       # Para parsear HTML
import json                          # Para guardar datos en formato JSON
import os                            # Para crear carpetas

# ============================================================================
# CONSTANTES - Configuración del scraper
# ============================================================================
URL = "https://books.toscrape.com/"
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
}
OUTPUT_FILE = "output/libros.json"

# Diccionario para convertir rating de texto a número
RATING_MAP = {
    "One": 1,
    "Two": 2,
    "Three": 3,
    "Four": 4,
    "Five": 5
}


# ============================================================================
# FUNCIÓN 1: Obtener el HTML de la página
# ============================================================================
def obtener_html(url):
    """
    Realiza una petición HTTP GET a la URL y devuelve el contenido HTML.

    Args:
        url (str): La URL de la página web a descargar

    Returns:
        str: El contenido HTML de la página, o None si hay error
    """

    # ┌─────────────────────────────────────────────────────────────────────┐
    # │ TODO 1: Realizar petición HTTP a la URL                             │
    # ├─────────────────────────────────────────────────────────────────────┤
    # │ OBJETIVO: Descargar el HTML de la página web                        │
    # │                                                                     │
    # │ PASOS:                                                              │
    # │   1. Usa requests.get(url, headers=HEADERS) para hacer la petición  │
    # │   2. Guarda el resultado en una variable llamada 'response'         │
    # │   3. Verifica que response.status_code sea 200 (éxito)              │
    # │   4. Si es 200, devuelve response.text (el HTML)                    │
    # │   5. Si no es 200, imprime un error y devuelve None                 │
    # │                                                                     │
    # │ EJEMPLO SIMILAR:                                                    │
    # │   response = requests.get("https://ejemplo.com", headers=HEADERS)   │
    # │   if response.status_code == 200:                                   │
    # │       return response.text                                          │
    # │                                                                     │
    # │ VERIFICACIÓN: Imprime response.status_code para comprobar           │
    # └─────────────────────────────────────────────────────────────────────┘

    # Escribe tu código aquí debajo:

    pass  # Elimina esta línea cuando escribas tu código


# ============================================================================
# FUNCIÓN 2: Parsear el HTML y encontrar los libros
# ============================================================================
def obtener_libros(html):
    """
    Parsea el HTML y encuentra todos los elementos de libros.

    Args:
        html (str): El contenido HTML de la página

    Returns:
        list: Lista de elementos BeautifulSoup, cada uno representa un libro
    """

    # ┌─────────────────────────────────────────────────────────────────────┐
    # │ TODO 2: Crear objeto BeautifulSoup y encontrar los libros           │
    # ├─────────────────────────────────────────────────────────────────────┤
    # │ OBJETIVO: Convertir el HTML en un objeto navegable y encontrar      │
    # │           todos los contenedores de libros                          │
    # │                                                                     │
    # │ PASOS:                                                              │
    # │   1. Crea un objeto BeautifulSoup:                                  │
    # │      soup = BeautifulSoup(html, 'lxml')                             │
    # │                                                                     │
    # │   2. Encuentra todos los libros usando el selector CSS:             │
    # │      libros = soup.select('article.product_pod')                    │
    # │                                                                     │
    # │   3. Devuelve la lista de libros                                    │
    # │                                                                     │
    # │ PISTA: Cada libro está dentro de un <article class="product_pod">  │
    # │        Puedes verlo en DevTools (ver README.md sección 🔍)          │
    # │                                                                     │
    # │ VERIFICACIÓN: print(len(libros)) debería mostrar 20                 │
    # └─────────────────────────────────────────────────────────────────────┘

    # Escribe tu código aquí debajo:

    pass  # Elimina esta línea cuando escribas tu código


# ============================================================================
# FUNCIÓN 3: Extraer información de un libro
# ============================================================================
def extraer_datos_libro(libro):
    """
    Extrae título, precio, rating y disponibilidad de un elemento libro.

    Args:
        libro: Elemento BeautifulSoup que representa un libro

    Returns:
        dict: Diccionario con los datos del libro
    """

    # ┌─────────────────────────────────────────────────────────────────────┐
    # │ TODO 3: Extraer el TÍTULO del libro                                 │
    # ├─────────────────────────────────────────────────────────────────────┤
    # │ OBJETIVO: Obtener el título del libro                               │
    # │                                                                     │
    # │ SELECTOR CSS: 'h3 a'                                                │
    # │ ATRIBUTO: El título está en el atributo 'title' del enlace          │
    # │                                                                     │
    # │ CÓDIGO:                                                             │
    # │   titulo = libro.select_one('h3 a')['title']                        │
    # │                                                                     │
    # │ EXPLICACIÓN:                                                        │
    # │   - select_one() encuentra el PRIMER elemento que coincide          │
    # │   - 'h3 a' significa: un enlace <a> dentro de un <h3>               │
    # │   - ['title'] accede al atributo title="..." del elemento           │
    # └─────────────────────────────────────────────────────────────────────┘

    # Escribe tu código aquí debajo:
    titulo = None  # Reemplaza None con tu código

    # ┌─────────────────────────────────────────────────────────────────────┐
    # │ TODO 4: Extraer el PRECIO del libro                                 │
    # ├─────────────────────────────────────────────────────────────────────┤
    # │ OBJETIVO: Obtener el precio y convertirlo a número decimal          │
    # │                                                                     │
    # │ SELECTOR CSS: 'p.price_color'                                       │
    # │                                                                     │
    # │ PASOS:                                                              │
    # │   1. Encuentra el elemento: libro.select_one('p.price_color')       │
    # │   2. Obtén el texto: .text.strip()                                  │
    # │   3. El texto es "£51.77", necesitas quedarte solo con números      │
    # │   4. Usa una comprensión para filtrar: solo dígitos y punto         │
    # │   5. Convierte a float: float(...)                                  │
    # │                                                                     │
    # │ CÓDIGO COMPLETO:                                                    │
    # │   precio_texto = libro.select_one('p.price_color').text.strip()     │
    # │   precio_limpio = ''.join(c for c in precio_texto                   │
    # │                          if c.isdigit() or c == '.')                │
    # │   precio = float(precio_limpio)                                     │
    # └─────────────────────────────────────────────────────────────────────┘

    # Escribe tu código aquí debajo:
    precio = None  # Reemplaza None con tu código

    # ┌─────────────────────────────────────────────────────────────────────┐
    # │ TODO 5: Extraer el RATING del libro                                 │
    # ├─────────────────────────────────────────────────────────────────────┤
    # │ OBJETIVO: Obtener el rating (1-5 estrellas) como número             │
    # │                                                                     │
    # │ SELECTOR CSS: 'p.star-rating'                                       │
    # │                                                                     │
    # │ EXPLICACIÓN:                                                        │
    # │   El rating está en la CLASE del elemento <p>. Por ejemplo:         │
    # │   <p class="star-rating Three"> → rating = 3                        │
    # │   <p class="star-rating Five"> → rating = 5                         │
    # │                                                                     │
    # │ PASOS:                                                              │
    # │   1. Encuentra el elemento: libro.select_one('p.star-rating')       │
    # │   2. Obtén sus clases: elemento['class']  → ['star-rating', 'Three']│
    # │   3. La segunda clase es el rating en texto: clases[1]              │
    # │   4. Usa RATING_MAP para convertir: RATING_MAP['Three'] → 3         │
    # │                                                                     │
    # │ CÓDIGO COMPLETO:                                                    │
    # │   rating_element = libro.select_one('p.star-rating')                │
    # │   rating_texto = rating_element['class'][1]  # Segunda clase        │
    # │   rating = RATING_MAP[rating_texto]                                 │
    # └─────────────────────────────────────────────────────────────────────┘

    # Escribe tu código aquí debajo:
    rating = None  # Reemplaza None con tu código

    # ┌─────────────────────────────────────────────────────────────────────┐
    # │ TODO 6: Extraer la DISPONIBILIDAD del libro                         │
    # ├─────────────────────────────────────────────────────────────────────┤
    # │ OBJETIVO: Saber si el libro está disponible (True/False)            │
    # │                                                                     │
    # │ SELECTOR CSS: 'p.instock.availability'                              │
    # │                                                                     │
    # │ EXPLICACIÓN:                                                        │
    # │   El texto del elemento contiene "In stock" si está disponible      │
    # │   Usamos "In stock" in texto para obtener True o False              │
    # │                                                                     │
    # │ CÓDIGO COMPLETO:                                                    │
    # │   disponibilidad_texto = libro.select_one('p.instock').text         │
    # │   disponible = "In stock" in disponibilidad_texto                   │
    # └─────────────────────────────────────────────────────────────────────┘

    # Escribe tu código aquí debajo:
    disponible = None  # Reemplaza None con tu código

    # Devolvemos un diccionario con todos los datos
    return {
        "titulo": titulo,
        "precio": precio,
        "rating": rating,
        "disponible": disponible
    }


# ============================================================================
# FUNCIÓN 4: Guardar datos en JSON
# ============================================================================
def guardar_json(datos, archivo):
    """
    Guarda una lista de diccionarios en un archivo JSON.

    Args:
        datos (list): Lista de diccionarios con los datos de los libros
        archivo (str): Ruta del archivo donde guardar
    """

    # ┌─────────────────────────────────────────────────────────────────────┐
    # │ TODO 7: Guardar los datos en formato JSON                           │
    # ├─────────────────────────────────────────────────────────────────────┤
    # │ OBJETIVO: Escribir los datos en un archivo .json                    │
    # │                                                                     │
    # │ PASOS:                                                              │
    # │   1. Abre el archivo en modo escritura:                             │
    # │      with open(archivo, 'w', encoding='utf-8') as f:                │
    # │                                                                     │
    # │   2. Usa json.dump() para escribir:                                 │
    # │      json.dump(datos, f, indent=2, ensure_ascii=False)              │
    # │                                                                     │
    # │ EXPLICACIÓN DE PARÁMETROS:                                          │
    # │   - indent=2: Formato legible con indentación de 2 espacios         │
    # │   - ensure_ascii=False: Permite caracteres especiales (ñ, á, etc.)  │
    # │                                                                     │
    # │ CÓDIGO COMPLETO:                                                    │
    # │   with open(archivo, 'w', encoding='utf-8') as f:                   │
    # │       json.dump(datos, f, indent=2, ensure_ascii=False)             │
    # └─────────────────────────────────────────────────────────────────────┘

    # Escribe tu código aquí debajo:

    pass  # Elimina esta línea cuando escribas tu código


# ============================================================================
# FUNCIÓN PRINCIPAL
# ============================================================================
def main():
    """
    Función principal que orquesta todo el proceso de scraping.
    """
    print("=" * 60)
    print("🕷️  INICIANDO WEB SCRAPER DE LIBROS")
    print("=" * 60)

    # Crear carpeta output si no existe
    os.makedirs("output", exist_ok=True)

    # Paso 1: Obtener HTML
    print("\n📥 Paso 1: Descargando página web...")
    html = obtener_html(URL)
    if html is None:
        print("❌ Error: No se pudo obtener el HTML")
        return
    print("✅ HTML descargado correctamente")

    # Paso 2: Encontrar libros
    print("\n🔍 Paso 2: Buscando libros en la página...")
    libros = obtener_libros(html)
    if libros is None:
        print("❌ Error: No se pudieron encontrar los libros")
        return
    print(f"✅ Se encontraron {len(libros)} libros")

    # Paso 3: Extraer datos de cada libro
    print("\n📊 Paso 3: Extrayendo datos de cada libro...")
    datos_libros = []
    for libro in libros:
        datos = extraer_datos_libro(libro)
        datos_libros.append(datos)
        print(f"   📖 {datos['titulo'][:40]}...")
    print(f"✅ Datos extraídos de {len(datos_libros)} libros")

    # Paso 4: Guardar en JSON
    print(f"\n💾 Paso 4: Guardando en {OUTPUT_FILE}...")
    guardar_json(datos_libros, OUTPUT_FILE)
    print(f"✅ Datos guardados en {OUTPUT_FILE}")

    # Resumen final
    print("\n" + "=" * 60)
    print("🎉 ¡SCRAPING COMPLETADO CON ÉXITO!")
    print("=" * 60)
    print(f"\n📁 Archivo generado: {OUTPUT_FILE}")
    print(f"📚 Total de libros: {len(datos_libros)}")
    print("\n💡 Abre el archivo JSON para ver los resultados")


# ============================================================================
# PUNTO DE ENTRADA
# ============================================================================
if __name__ == "__main__":
    main()

