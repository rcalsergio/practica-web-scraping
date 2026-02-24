"""
╔═══════════════════════════════════════════════════════════════════════════════╗
║                    RETO AVANZADO: SCRAPING CON PAGINACIÓN                     ║
║                                                                               ║
║  Objetivo: Extraer TODOS los libros de TODAS las páginas (50 páginas)         ║
║  Este es un ejercicio opcional para alumnos que terminen antes                ║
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
# FUNCIONES AUXILIARES (ya implementadas)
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

    # ┌─────────────────────────────────────────────────────────────────────┐
    # │ TODO 1: Encontrar el número total de páginas                        │
    # ├─────────────────────────────────────────────────────────────────────┤
    # │ OBJETIVO: Extraer cuántas páginas hay en total                      │
    # │                                                                     │
    # │ PISTA: En la parte inferior de la página hay un texto que dice:     │
    # │        "Page 1 of 50"                                               │
    # │                                                                     │
    # │ SELECTOR CSS: 'li.current'                                          │
    # │                                                                     │
    # │ PASOS:                                                              │
    # │   1. Crea el objeto BeautifulSoup                                   │
    # │   2. Busca el elemento: soup.select_one('li.current')               │
    # │   3. Obtén el texto: "Page 1 of 50"                                 │
    # │   4. Extrae el número 50:                                           │
    # │      - Usa .split() para dividir por espacios                       │
    # │      - El último elemento [-1] es "50"                              │
    # │      - Conviértelo a int()                                          │
    # │                                                                     │
    # │ CÓDIGO:                                                             │
    # │   soup = BeautifulSoup(html, 'lxml')                                │
    # │   paginacion = soup.select_one('li.current')                        │
    # │   texto = paginacion.text.strip()  # "Page 1 of 50"                 │
    # │   total = int(texto.split()[-1])   # 50                             │
    # │   return total                                                      │
    # └─────────────────────────────────────────────────────────────────────┘

    # Escribe tu código aquí debajo:

    pass  # Elimina esta línea cuando escribas tu código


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

    if total_paginas is None:
        print("❌ Error al obtener el número de páginas")
        return []

    print(f"✅ Total de páginas encontradas: {total_paginas}")

    # ┌─────────────────────────────────────────────────────────────────────┐
    # │ TODO 2: Recorrer todas las páginas y extraer los libros             │
    # ├─────────────────────────────────────────────────────────────────────┤
    # │ OBJETIVO: Iterar por todas las páginas y extraer todos los libros   │
    # │                                                                     │
    # │ PASOS:                                                              │
    # │   1. Usa un bucle for: for pagina in range(1, total_paginas + 1):   │
    # │                                                                     │
    # │   2. Construye la URL de cada página:                               │
    # │      url = URL_BASE.format(pagina)                                  │
    # │      Esto convierte "page-{}.html" en "page-1.html", "page-2.html"  │
    # │                                                                     │
    # │   3. Obtén el HTML: html = obtener_html(url)                        │
    # │                                                                     │
    # │   4. Parsea y encuentra los libros:                                 │
    # │      soup = BeautifulSoup(html, 'lxml')                             │
    # │      libros = soup.select('article.product_pod')                    │
    # │                                                                     │
    # │   5. Extrae datos de cada libro y añádelos a todos_los_libros:      │
    # │      for libro in libros:                                           │
    # │          datos = extraer_datos_libro(libro)                         │
    # │          todos_los_libros.append(datos)                             │
    # │                                                                     │
    # │   6. IMPORTANTE: Añade una pausa entre peticiones para no           │
    # │      sobrecargar el servidor:                                       │
    # │      time.sleep(0.5)  # Espera 0.5 segundos                         │
    # │                                                                     │
    # │   7. Muestra progreso: print(f"Página {pagina}/{total_paginas}")    │
    # └─────────────────────────────────────────────────────────────────────┘

    # Escribe tu código aquí debajo:

    pass  # Elimina esta línea cuando escribas tu código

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

    print(f"\n📊 Estadísticas:")
    print(f"   💰 Precio promedio: £{sum(precios)/len(precios):.2f}")
    print(f"   💰 Precio mínimo: £{min(precios):.2f}")
    print(f"   💰 Precio máximo: £{max(precios):.2f}")
    print(f"   ⭐ Rating promedio: {sum(ratings)/len(ratings):.1f}")


# ============================================================================
# PUNTO DE ENTRADA
# ============================================================================
if __name__ == "__main__":
    main()

