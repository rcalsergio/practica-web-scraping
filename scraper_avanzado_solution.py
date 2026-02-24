"""
╔═══════════════════════════════════════════════════════════════════════════════╗
║              SOLUCIÓN RETO AVANZADO: SCRAPING CON PAGINACIÓN                  ║
║                                                                               ║
║  Solución completa del ejercicio de paginación.                               ║
║  ¡Intenta completar scraper_avanzado_skeleton.py antes de mirar aquí!         ║
╚═══════════════════════════════════════════════════════════════════════════════╝
"""

# ============================================================================
# IMPORTS
# ============================================================================
import requests
from bs4 import BeautifulSoup
import json
import os
import time  # Para añadir pausas entre peticiones

# ============================================================================
# CONSTANTES
# ============================================================================
URL_BASE = "https://books.toscrape.com/catalogue/page-{}.html"
URL_PRIMERA = "https://books.toscrape.com/"
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
}
OUTPUT_FILE = "output/libros_completo.json"

RATING_MAP = {
    "One": 1,
    "Two": 2,
    "Three": 3,
    "Four": 4,
    "Five": 5
}


# ============================================================================
# FUNCIONES AUXILIARES
# ============================================================================
def obtener_html(url):
    """Obtiene el HTML de una URL."""
    try:
        response = requests.get(url, headers=HEADERS)
        if response.status_code == 200:
            return response.text
        return None
    except requests.RequestException:
        return None


def extraer_datos_libro(libro):
    """Extrae datos de un elemento libro."""
    titulo = libro.select_one('h3 a')['title']
    precio_texto = libro.select_one('p.price_color').text.strip()
    precio_limpio = ''.join(c for c in precio_texto if c.isdigit() or c == '.')
    precio = float(precio_limpio)
    rating = RATING_MAP[libro.select_one('p.star-rating')['class'][1]]
    disponible = "In stock" in libro.select_one('p.instock').text

    return {
        "titulo": titulo,
        "precio": precio,
        "rating": rating,
        "disponible": disponible
    }


# ============================================================================
# FUNCIÓN PARA OBTENER NÚMERO TOTAL DE PÁGINAS
# ============================================================================
def obtener_total_paginas(html):
    """
    Obtiene el número total de páginas disponibles.

    Args:
        html (str): HTML de la primera página

    Returns:
        int: Número total de páginas
    """
    # Parseamos el HTML
    soup = BeautifulSoup(html, 'lxml')

    # Buscamos el elemento que contiene "Page 1 of 50"
    paginacion = soup.select_one('li.current')

    # Extraemos el texto y lo limpiamos
    texto = paginacion.text.strip()  # "Page 1 of 50"

    # Dividimos por espacios y tomamos el último elemento
    total = int(texto.split()[-1])  # 50

    return total


# ============================================================================
# FUNCIÓN PRINCIPAL CON PAGINACIÓN
# ============================================================================
def scrape_todas_paginas():
    """
    Extrae los libros de todas las páginas disponibles.

    Returns:
        list: Lista con todos los libros de todas las páginas
    """
    todos_los_libros = []

    # Primero obtenemos el número total de páginas
    print("📊 Obteniendo número total de páginas...")
    html_primera = obtener_html(URL_PRIMERA)

    if html_primera is None:
        print("❌ Error al obtener la primera página")
        return []

    total_paginas = obtener_total_paginas(html_primera)
    print(f"✅ Total de páginas encontradas: {total_paginas}")

    # Recorremos todas las páginas
    for pagina in range(1, total_paginas + 1):
        # Construimos la URL de la página actual
        url = URL_BASE.format(pagina)

        # Mostramos progreso
        print(f"   📄 Procesando página {pagina}/{total_paginas}...", end=" ")

        # Obtenemos el HTML de la página
        html = obtener_html(url)

        if html is None:
            print("❌ Error")
            continue

        # Parseamos y encontramos los libros
        soup = BeautifulSoup(html, 'lxml')
        libros = soup.select('article.product_pod')

        # Extraemos datos de cada libro
        for libro in libros:
            datos = extraer_datos_libro(libro)
            todos_los_libros.append(datos)

        print(f"✅ {len(libros)} libros extraídos")

        # Pausa de cortesía para no sobrecargar el servidor
        # Esto es una BUENA PRÁCTICA en web scraping
        time.sleep(0.3)

    return todos_los_libros


# ============================================================================
# FUNCIÓN PRINCIPAL
# ============================================================================
def main():
    """
    Función principal del scraper con paginación.
    """
    print("=" * 60)
    print("🕷️  SCRAPER AVANZADO - TODAS LAS PÁGINAS")
    print("=" * 60)

    os.makedirs("output", exist_ok=True)

    # Ejecutar el scraping de todas las páginas
    print("\n🚀 Iniciando extracción de TODOS los libros...")
    print("⏳ Este proceso puede tardar unos minutos...\n")

    todos_los_libros = scrape_todas_paginas()

    if not todos_los_libros:
        print("❌ No se pudieron extraer los libros")
        return

    # Guardar resultados
    print(f"\n💾 Guardando {len(todos_los_libros)} libros en {OUTPUT_FILE}...")
    with open(OUTPUT_FILE, 'w', encoding='utf-8') as f:
        json.dump(todos_los_libros, f, indent=2, ensure_ascii=False)

    # Estadísticas finales
    print("\n" + "=" * 60)
    print("🎉 ¡SCRAPING COMPLETO!")
    print("=" * 60)
    print(f"\n📚 Total de libros extraídos: {len(todos_los_libros)}")
    print(f"📁 Archivo generado: {OUTPUT_FILE}")

    # Calcular algunas estadísticas
    precios = [libro['precio'] for libro in todos_los_libros]
    ratings = [libro['rating'] for libro in todos_los_libros]
    disponibles = sum(1 for libro in todos_los_libros if libro['disponible'])

    print(f"\n📊 Estadísticas:")
    print(f"   💰 Precio promedio: £{sum(precios)/len(precios):.2f}")
    print(f"   💰 Precio mínimo: £{min(precios):.2f}")
    print(f"   💰 Precio máximo: £{max(precios):.2f}")
    print(f"   ⭐ Rating promedio: {sum(ratings)/len(ratings):.1f}")
    print(f"   📦 Libros disponibles: {disponibles}/{len(todos_los_libros)}")

    # Distribución por rating
    print(f"\n📈 Distribución por rating:")
    for i in range(1, 6):
        count = sum(1 for libro in todos_los_libros if libro['rating'] == i)
        barra = '█' * (count // 10)
        print(f"   {'⭐' * i}: {count:3d} libros {barra}")


# ============================================================================
# PUNTO DE ENTRADA
# ============================================================================
if __name__ == "__main__":
    main()

