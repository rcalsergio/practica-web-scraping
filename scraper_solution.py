"""
╔═══════════════════════════════════════════════════════════════════════════════╗
║                    SOLUCIÓN: WEB SCRAPING CON BEAUTIFULSOUP                   ║
║                                                                               ║
║  Este archivo contiene la solución completa y comentada.                      ║
║  ¡Intenta completar scraper_skeleton.py antes de mirar aquí!                  ║
╚═══════════════════════════════════════════════════════════════════════════════╝
"""

# ============================================================================
# IMPORTS
# ============================================================================
import requests                      # Para hacer peticiones HTTP a páginas web
from bs4 import BeautifulSoup       # Para parsear y navegar el HTML
import json                          # Para guardar datos en formato JSON
import os                            # Para operaciones del sistema de archivos

# ============================================================================
# CONSTANTES
# ============================================================================
URL = "https://books.toscrape.com/"
HEADERS = {
    # User-Agent simula ser un navegador real para evitar bloqueos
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
    try:
        # Realizamos la petición GET con headers para simular un navegador
        response = requests.get(url, headers=HEADERS)

        # Verificamos que la respuesta sea exitosa (código 200)
        if response.status_code == 200:
            return response.text  # Devolvemos el HTML como texto
        else:
            print(f"Error: Código de estado {response.status_code}")
            return None

    except requests.RequestException as e:
        # Capturamos cualquier error de conexión
        print(f"Error de conexión: {e}")
        return None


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
    # Creamos el objeto BeautifulSoup con el parser lxml (más rápido)
    soup = BeautifulSoup(html, 'lxml')

    # Buscamos todos los artículos con clase "product_pod"
    # Cada uno de estos elementos contiene la información de un libro
    libros = soup.select('article.product_pod')

    return libros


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
    # TÍTULO: Está en el atributo 'title' del enlace dentro del h3
    # HTML: <h3><a href="..." title="A Light in the Attic">A Light in the ...</a></h3>
    titulo = libro.select_one('h3 a')['title']

    # PRECIO: Está en el texto del párrafo con clase "price_color"
    # HTML: <p class="price_color">£51.77</p>
    precio_texto = libro.select_one('p.price_color').text.strip()
    # Quitamos cualquier símbolo de moneda (£, Â, etc.) dejando solo números y punto
    precio_limpio = ''.join(c for c in precio_texto if c.isdigit() or c == '.')
    precio = float(precio_limpio)

    # RATING: Está en la segunda clase del párrafo con clase "star-rating"
    # HTML: <p class="star-rating Three">
    rating_element = libro.select_one('p.star-rating')
    # El elemento tiene dos clases: ['star-rating', 'Three']
    # Tomamos la segunda (índice 1) que es el rating en texto
    rating_texto = rating_element['class'][1]
    # Convertimos el texto a número usando nuestro diccionario
    rating = RATING_MAP[rating_texto]

    # DISPONIBILIDAD: Verificamos si contiene "In stock"
    # HTML: <p class="instock availability">In stock</p>
    disponibilidad_texto = libro.select_one('p.instock').text
    disponible = "In stock" in disponibilidad_texto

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
    # Abrimos el archivo en modo escritura con codificación UTF-8
    with open(archivo, 'w', encoding='utf-8') as f:
        # json.dump escribe los datos en formato JSON
        # indent=2: hace el JSON legible con indentación
        # ensure_ascii=False: permite caracteres especiales como ñ, á, etc.
        json.dump(datos, f, indent=2, ensure_ascii=False)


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
    if libros is None or len(libros) == 0:
        print("❌ Error: No se pudieron encontrar los libros")
        return
    print(f"✅ Se encontraron {len(libros)} libros")

    # Paso 3: Extraer datos de cada libro
    print("\n📊 Paso 3: Extrayendo datos de cada libro...")
    datos_libros = []
    for libro in libros:
        datos = extraer_datos_libro(libro)
        datos_libros.append(datos)
        # Mostramos los primeros 40 caracteres del título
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

    # Mostramos una muestra de los datos
    print("\n📋 Muestra de los primeros 3 libros:")
    print("-" * 40)
    for libro in datos_libros[:3]:
        print(f"   Título: {libro['titulo'][:35]}...")
        print(f"   Precio: £{libro['precio']}")
        print(f"   Rating: {'⭐' * libro['rating']}")
        print(f"   Disponible: {'Sí' if libro['disponible'] else 'No'}")
        print("-" * 40)

    print("\n💡 Abre el archivo JSON para ver todos los resultados")


# ============================================================================
# PUNTO DE ENTRADA
# ============================================================================
if __name__ == "__main__":
    main()

