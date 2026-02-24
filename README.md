# 🕷️ Práctica: Web Scraping con BeautifulSoup

## 📋 Tabla de Contenidos

1. [🎯 Objetivo de la práctica](#-objetivo-de-la-práctica)
2. [📚 ¿Qué es Web Scraping?](#-qué-es-web-scraping)
3. [🛠️ Herramientas que usaremos](#️-herramientas-que-usaremos)
4. [⚙️ Instalación del entorno](#️-instalación-del-entorno)
5. [🔍 Cómo inspeccionar elementos web](#-cómo-inspeccionar-elementos-web)
6. [📝 Ejercicios guiados](#-ejercicios-guiados)
7. [▶️ Ejecución y verificación](#️-ejecución-y-verificación)
8. [🏆 Reto avanzado: Paginación](#-reto-avanzado-paginación)
9. [📖 Referencias y recursos](#-referencias-y-recursos)

---

## 🎯 Objetivo de la práctica

En esta práctica aprenderás a:

- ✅ Realizar peticiones HTTP a páginas web usando `requests`
- ✅ Parsear y navegar documentos HTML con `BeautifulSoup`
- ✅ Usar selectores CSS para encontrar elementos específicos
- ✅ Extraer información estructurada de páginas web
- ✅ Guardar los datos extraídos en formato JSON

**Página objetivo:** [https://books.toscrape.com](https://books.toscrape.com)

Esta es una página de prueba diseñada específicamente para practicar web scraping de forma legal y ética.

---

## 📚 ¿Qué es Web Scraping?

El **Web Scraping** es una técnica para extraer información de páginas web de forma automatizada. Consiste en:

1. **Descargar** el HTML de una página web
2. **Parsear** (analizar) el HTML para entender su estructura
3. **Extraer** los datos que nos interesan
4. **Almacenar** los datos en un formato útil (JSON, CSV, base de datos...)

### ¿Por qué usar Web Scraping?

| ✅ Casos válidos | ❌ Casos problemáticos |
|-----------------|----------------------|
| La web no tiene API pública | La web tiene API disponible |
| Datos públicos sin restricciones | Datos protegidos por login |
| Uso personal o educativo | Uso comercial sin permiso |
| Respetas robots.txt y límites | Sobrecarga del servidor |

### ⚖️ Consideraciones éticas y legales

1. **Revisa los términos de servicio** de la web
2. **Respeta el archivo `robots.txt`** (indica qué se puede scrapear)
3. **No sobrecargues el servidor** (añade pausas entre peticiones)
4. **No scrapees datos personales** sin consentimiento
5. **Usa los datos de forma responsable**

> 💡 **Nota:** `books.toscrape.com` es una web creada específicamente para practicar scraping, por lo que no hay problemas legales ni éticos.

---

## 🛠️ Herramientas que usaremos

### BeautifulSoup vs otras alternativas

| Herramienta | Uso principal | Complejidad |
|-------------|---------------|-------------|
| **BeautifulSoup** | Páginas estáticas (HTML simple) | ⭐ Fácil |
| Scrapy | Proyectos grandes, múltiples webs | ⭐⭐⭐ Avanzado |
| Selenium | Páginas dinámicas (JavaScript) | ⭐⭐ Intermedio |

### Librerías que instalaremos

```
beautifulsoup4  → Parsear y navegar HTML
requests        → Hacer peticiones HTTP
lxml            → Parser rápido para HTML
```

---

## ⚙️ Instalación del entorno

### Paso 1: Crear entorno virtual (recomendado)

```bash
# Crear entorno virtual
python -m venv venv

# Activar entorno virtual
# En macOS/Linux:
source venv/bin/activate

# En Windows:
venv\Scripts\activate
```

### Paso 2: Instalar dependencias

```bash
pip install -r requirements.txt
```

### Paso 3: Verificar instalación

```bash
python -c "import requests; from bs4 import BeautifulSoup; print('✅ Todo instalado correctamente')"
```

---

## 🔍 Cómo inspeccionar elementos web

Para hacer web scraping necesitas **identificar los selectores CSS** de los elementos que quieres extraer. Para ello usaremos las **DevTools** (Herramientas de Desarrollador) del navegador.

### Paso 1: Abrir DevTools

1. Abre [https://books.toscrape.com](https://books.toscrape.com) en tu navegador
2. Haz **clic derecho** en cualquier parte de la página
3. Selecciona **"Inspeccionar"** o **"Inspect"**

También puedes usar el atajo de teclado:
- **Windows/Linux:** `F12` o `Ctrl + Shift + I`
- **macOS:** `Cmd + Option + I`

![Cómo abrir DevTools](img/01_abrir_devtools.png)

### Paso 2: Identificar el contenedor de cada libro

1. En DevTools, haz clic en el icono de selección (🔍 flecha en esquina superior izquierda)
2. Pasa el cursor sobre un libro en la página
3. Observa que cada libro está dentro de un `<article class="product_pod">`

**Selector CSS:** `article.product_pod`

![Selector del contenedor de libro](img/02_selector_libro.png)

### Paso 3: Encontrar el selector del título

1. Expande el elemento `<article class="product_pod">`
2. Busca el `<h3>` que contiene un `<a>` con el título
3. El título está en el atributo `title` del enlace

**Selector CSS:** `h3 a`  
**Atributo:** `title`

![Selector del título](img/03_selector_titulo.png)

### Paso 4: Encontrar el selector del precio

1. Busca el elemento `<p class="price_color">`
2. El precio está en el texto del elemento: `£51.77`

**Selector CSS:** `p.price_color`

![Selector del precio](img/04_selector_precio.png)

### Paso 5: Identificar el rating

1. Busca el elemento `<p class="star-rating Three">`
2. El rating está en la **segunda clase** del elemento
3. Puede ser: `One`, `Two`, `Three`, `Four`, `Five`

**Selector CSS:** `p.star-rating`  
**Clase:** Segunda clase (índice 1)

![Selector del rating](img/05_selector_rating.png)

### Resumen de selectores

| Dato | Selector CSS | Cómo obtener el valor |
|------|--------------|----------------------|
| Contenedor libro | `article.product_pod` | - |
| Título | `h3 a` | Atributo `title` |
| Precio | `p.price_color` | Texto (quitar `£`) |
| Rating | `p.star-rating` | Segunda clase |
| Disponibilidad | `p.instock` | Buscar "In stock" en texto |

---

## 📝 Ejercicios guiados

Abre el archivo `scraper_skeleton.py` y completa los TODOs en orden.

### Ejercicio 1: Realizar petición HTTP

**Archivo:** `scraper_skeleton.py` → Función `obtener_html()`

**Objetivo:** Descargar el HTML de la página web

```python
# Lo que debes escribir:
response = requests.get(url, headers=HEADERS)
if response.status_code == 200:
    return response.text
else:
    print(f"Error: Código de estado {response.status_code}")
    return None
```

**Explicación:**
- `requests.get()` hace una petición GET a la URL
- `headers=HEADERS` envía cabeceras que simulan un navegador
- `status_code == 200` significa que la petición fue exitosa
- `response.text` contiene el HTML como string

---

### Ejercicio 2: Crear objeto BeautifulSoup

**Archivo:** `scraper_skeleton.py` → Función `obtener_libros()`

**Objetivo:** Parsear el HTML y encontrar todos los libros

```python
# Lo que debes escribir:
soup = BeautifulSoup(html, 'lxml')
libros = soup.select('article.product_pod')
return libros
```

**Explicación:**
- `BeautifulSoup(html, 'lxml')` convierte el HTML en un objeto navegable
- `soup.select()` encuentra TODOS los elementos que coinciden con el selector
- `'article.product_pod'` es el selector CSS que identifica cada libro

---

### Ejercicio 3: Extraer el título

**Archivo:** `scraper_skeleton.py` → Función `extraer_datos_libro()`

**Objetivo:** Obtener el título del libro

```python
# Lo que debes escribir:
titulo = libro.select_one('h3 a')['title']
```

**Explicación:**
- `select_one()` encuentra el PRIMER elemento que coincide
- `'h3 a'` significa: un enlace `<a>` dentro de un `<h3>`
- `['title']` accede al atributo `title="..."` del elemento

---

### Ejercicio 4: Extraer el precio

**Archivo:** `scraper_skeleton.py` → Función `extraer_datos_libro()`

**Objetivo:** Obtener el precio como número decimal

```python
# Lo que debes escribir:
precio_texto = libro.select_one('p.price_color').text.strip()
precio_limpio = ''.join(c for c in precio_texto if c.isdigit() or c == '.')
precio = float(precio_limpio)
```

**Explicación:**
- `.text.strip()` obtiene el contenido de texto del elemento (`£51.77`) y quita espacios
- La comprensión de lista filtra solo dígitos y el punto decimal
- `float()` convierte el string limpio a número decimal

---

### Ejercicio 5: Extraer el rating

**Archivo:** `scraper_skeleton.py` → Función `extraer_datos_libro()`

**Objetivo:** Obtener el rating como número (1-5)

```python
# Lo que debes escribir:
rating_element = libro.select_one('p.star-rating')
rating_texto = rating_element['class'][1]
rating = RATING_MAP[rating_texto]
```

**Explicación:**
- El elemento tiene clases como `['star-rating', 'Three']`
- `['class']` devuelve la lista de clases
- `[1]` obtiene la segunda clase (el rating en texto)
- `RATING_MAP` convierte `'Three'` → `3`

---

### Ejercicio 6: Extraer disponibilidad

**Archivo:** `scraper_skeleton.py` → Función `extraer_datos_libro()`

**Objetivo:** Saber si el libro está disponible (True/False)

```python
# Lo que debes escribir:
disponibilidad_texto = libro.select_one('p.instock').text
disponible = "In stock" in disponibilidad_texto
```

**Explicación:**
- El texto contiene `"In stock"` si está disponible
- `"In stock" in texto` devuelve `True` o `False`

---

### Ejercicio 7: Guardar en JSON

**Archivo:** `scraper_skeleton.py` → Función `guardar_json()`

**Objetivo:** Escribir los datos en un archivo JSON

```python
# Lo que debes escribir:
with open(archivo, 'w', encoding='utf-8') as f:
    json.dump(datos, f, indent=2, ensure_ascii=False)
```

**Explicación:**
- `with open()` abre el archivo de forma segura
- `'w'` = modo escritura
- `encoding='utf-8'` permite caracteres especiales
- `json.dump()` escribe los datos en formato JSON
- `indent=2` hace el JSON legible
- `ensure_ascii=False` mantiene caracteres como `ñ`, `á`, etc.

---

## ▶️ Ejecución y verificación

### Ejecutar el scraper

```bash
# Ejecutar tu solución
python scraper_skeleton.py

# O ejecutar la solución completa
python scraper_solution.py
```

### Salida esperada

```
============================================================
🕷️  INICIANDO WEB SCRAPER DE LIBROS
============================================================

📥 Paso 1: Descargando página web...
✅ HTML descargado correctamente

🔍 Paso 2: Buscando libros en la página...
✅ Se encontraron 20 libros

📊 Paso 3: Extrayendo datos de cada libro...
   📖 A Light in the Attic...
   📖 Tipping the Velvet...
   ...
✅ Datos extraídos de 20 libros

💾 Paso 4: Guardando en output/libros.json...
✅ Datos guardados en output/libros.json

============================================================
🎉 ¡SCRAPING COMPLETADO CON ÉXITO!
============================================================
```

### Verificar el resultado

Abre `output/libros.json` y verifica que contiene algo como:

```json
[
  {
    "titulo": "A Light in the Attic",
    "precio": 51.77,
    "rating": 3,
    "disponible": true
  },
  {
    "titulo": "Tipping the Velvet",
    "precio": 53.74,
    "rating": 1,
    "disponible": true
  }
]
```

---

## 🏆 Reto avanzado: Paginación

**Para alumnos que terminen antes**

La página principal solo muestra 20 libros, pero hay **1000 libros en total** distribuidos en **50 páginas**.

### Objetivo del reto

Modificar el scraper para extraer **TODOS** los libros de **TODAS** las páginas.

### Archivos

- `scraper_avanzado_skeleton.py` → Esqueleto con TODOs
- `scraper_avanzado_solution.py` → Solución completa

### Conceptos nuevos

1. **URLs con patrón:** Las páginas siguen el patrón:
   - `https://books.toscrape.com/catalogue/page-1.html`
   - `https://books.toscrape.com/catalogue/page-2.html`
   - ...
   - `https://books.toscrape.com/catalogue/page-50.html`

2. **Pausas entre peticiones:** Es importante añadir `time.sleep(0.5)` entre peticiones para no sobrecargar el servidor.

3. **Detectar número de páginas:** El texto "Page 1 of 50" indica cuántas páginas hay.

### Ejecutar el reto

```bash
# Tu solución
python scraper_avanzado_skeleton.py

# Solución completa
python scraper_avanzado_solution.py
```

### Resultado esperado

- Archivo: `output/libros_completo.json`
- Total: **1000 libros**
- Tiempo aproximado: 2-3 minutos (por las pausas de cortesía)

---

## 📖 Referencias y recursos

### Documentación oficial

- [BeautifulSoup Documentation](https://www.crummy.com/software/BeautifulSoup/bs4/doc/)
- [Requests Documentation](https://requests.readthedocs.io/)
- [CSS Selectors Reference (MDN)](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_Selectors)

### Tutoriales recomendados

- [Real Python - Beautiful Soup Tutorial](https://realpython.com/beautiful-soup-web-scraper-python/)
- [Web Scraping with Python (O'Reilly)](https://www.oreilly.com/library/view/web-scraping-with/9781491985564/)

### Selectores CSS más usados

| Selector | Descripción | Ejemplo |
|----------|-------------|---------|
| `tag` | Por nombre de etiqueta | `p`, `div`, `a` |
| `.clase` | Por clase | `.price_color` |
| `#id` | Por ID | `#header` |
| `tag.clase` | Etiqueta con clase | `p.price_color` |
| `padre hijo` | Descendiente | `div p` |
| `padre > hijo` | Hijo directo | `ul > li` |
| `[atributo]` | Tiene atributo | `[href]` |
| `[attr=valor]` | Atributo con valor | `[type="text"]` |

### Métodos útiles de BeautifulSoup

| Método | Descripción |
|--------|-------------|
| `soup.select('selector')` | Encuentra TODOS los elementos |
| `soup.select_one('selector')` | Encuentra el PRIMER elemento |
| `elemento.text` | Obtiene el texto del elemento |
| `elemento['atributo']` | Obtiene un atributo |
| `elemento['class']` | Lista de clases |
| `elemento.find('tag')` | Busca por etiqueta |
| `elemento.find_all('tag')` | Busca todos por etiqueta |

---

## 🆘 Solución de problemas comunes

### Error: `ModuleNotFoundError: No module named 'bs4'`

```bash
pip install beautifulsoup4
```

### Error: `ConnectionError` o timeout

- Verifica tu conexión a internet
- La web puede estar temporalmente caída
- Intenta de nuevo en unos minutos

### El JSON está vacío o tiene `null`

- Revisa que completaste todos los TODOs
- Verifica los selectores CSS en DevTools
- Compara con la solución en `scraper_solution.py`

### Caracteres raros en el JSON

- Asegúrate de usar `encoding='utf-8'` al abrir archivos
- Usa `ensure_ascii=False` en `json.dump()`

---

## 📁 Estructura del proyecto

```
PythonProject/
├── README.md                      # Esta guía
├── requirements.txt               # Dependencias
├── scraper_skeleton.py            # 📝 Ejercicio principal (completa los TODOs)
├── scraper_solution.py            # ✅ Solución del ejercicio principal
├── scraper_avanzado_skeleton.py   # 🏆 Reto avanzado (paginación)
├── scraper_avanzado_solution.py   # ✅ Solución del reto avanzado
├── img/                           # Capturas de pantalla
│   ├── 01_abrir_devtools.png
│   ├── 02_selector_libro.png
│   ├── 03_selector_titulo.png
│   ├── 04_selector_precio.png
│   └── 05_selector_rating.png
└── output/                        # Resultados (JSON)
    └── libros.json                # Se genera al ejecutar
```

---

**¡Buena suerte con la práctica! 🚀**

