## 👤 Autor

**Emanuelle Perez Martinez**

Proyecto desarrollado como parte de un portafolio personal en Python enfocado en Machine Learning aplicado, arquitectura modular y buenas prácticas de ingeniería de software.

---

# ML Recommender — Películas y Videojuegos con IA Generativa

Sistema de recomendación por contenido combinado con IA generativa (Google Gemini),
desarrollado en Python con scikit-learn y arquitectura modular.

![Versión Python](https://img.shields.io/badge/python-3.10%2B-blue)
![Licencia MIT](https://img.shields.io/badge/license-MIT-green)
![Tests](https://img.shields.io/badge/tests-pytest-orange)
![Gemini](https://img.shields.io/badge/AI-Gemini%202.5%20Flash-purple)

---

## 🎯 Características

- **Recomendación de películas**: similitud por género con TF-IDF + cosine similarity (formato MovieLens).
- **Recomendación de videojuegos**: similitud por nombre, plataforma, género y publisher (formato VGSales).
- **Modo relajación**: penaliza géneros intensos y premia géneros tranquilos al recomendar juegos.
- **IA generativa**: Gemini 2.5 Flash interpreta consultas en lenguaje natural y genera explicaciones personalizadas.
- **Interfaz de consola** interactiva en español.
- **Pruebas unitarias** para toda la lógica ML (con mocks de la API de Gemini).
- **Gestión segura de secretos** con `python-dotenv`.

---

## 🚀 Instalación

### Requisitos

- Python 3.10 o superior.
- Una API Key de [Google AI Studio](https://aistudio.google.com/app/apikey).

### Clonar el repositorio

```bash
git clone https://github.com/emmpm2007-ui/ml-recommender.git
cd ml-recommender
```

### Crear entorno virtual e instalar dependencias

```bash
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### Configurar la API Key

```bash
cp .env.example .env
# Edita .env y añade tu clave:
# GEMINI_API_KEY=tu_clave_aquí
```

### Descargar los datasets

Para que el sistema funcione correctamente, necesitas dos archivos de datos principales:

| Dataset | Fuente | Archivo esperado |
|---------|--------|------------------|
| MovieLens (ml-latest-small) | [grouplens.org](https://grouplens.org/datasets/movielens/) | `movies.csv` |
| Video Game Sales | [Kaggle VGSales](https://www.kaggle.com/datasets/gregorut/videogamesales) | `vgsales.csv` |

📌 **Instrucciones:**
1. Descarga ambos datasets desde las fuentes oficiales indicadas en la tabla.  
2. Renombra los archivos descargados para que coincidan con los nombres esperados (`movies.csv` y `vgsales.csv`).  
3. Coloca los archivos en la **raíz del proyecto** (junto a `main.py`).  
4. Ten en cuenta que estos archivos están en `.gitignore` debido a su tamaño, por lo que no se subirán al repositorio.  

⚠️ **Nota importante:**  
Al trabajar con datasets grandes, puede aparecer un error de memoria al calcular matrices de similitud completas (ej. `ArrayMemoryError`). Esto ocurre porque el sistema intenta cargar todos los datos en RAM.  

✅ **Soluciones recomendadas:**
- Usar un subconjunto de datos (ej. las primeras 5,000 filas).  
- Implementar algoritmos de búsqueda aproximada como **NearestNeighbors** de `scikit-learn` o librerías optimizadas como **Faiss** o **Annoy**.  
- Reducir el tipo de dato de `float64` a `float32` para disminuir el consumo de memoria.  

De esta forma, podrás ejecutar el proyecto sin que tu computadora se quede sin recursos.
---

## ▶️ Uso

```bash
python main.py
```

```
🎮🎬 SISTEMA DE RECOMENDACIÓN + IA GENERATIVA 🎬🎮
1. Películas (movies.csv)
2. Videojuegos (vgsales.csv)
Elige 1 o 2: 1

🎬 Tu consulta (o 'salir'): Recomiéndame algo parecido a Toy Story

🎥 Recomendaciones:
  1. A Bug's Life (1998)
  2. Antz (1998)
  ...

💬 ¡Estas películas te encantarán! Comparten el espíritu de aventura...
```

### Consultas de ejemplo

**Películas**
- `Recomiéndame algo parecido a Toy Story`
- `Quiero ver algo como Matrix`

**Videojuegos**
- `Algo como Dark Souls pero relajante`
- `Juegos similares a Minecraft`
- `Algo tranquilo parecido a The Sims`

---

## 🧪 Tests

```bash
pytest
```

Los tests usan mocks de la API de Gemini para ser completamente offline y deterministas.

```bash
pytest -v                   # salida detallada
pytest tests/test_movie.py  # solo un módulo
```

---

## 🗂️ Estructura del proyecto

```
ml-recommender/
├── .env.example            ← plantilla de variables de entorno
├── .gitignore
├── LICENSE
├── CONTRIBUTING.md
├── CODE_OF_CONDUCT.md
├── README.md
├── pyproject.toml
├── requirements.txt
├── main.py                 ← punto de entrada CLI
├── docs/
│   └── TECHNICAL.md        ← arquitectura y decisiones de diseño
├── src/
│   └── recommender/
│       ├── __init__.py
│       ├── generative.py   ← cliente Gemini (singleton)
│       ├── movie.py        ← MovieRecommender
│       └── game.py         ← GameRecommender
└── tests/
    ├── __init__.py
    ├── test_movie.py
    ├── test_game.py
    └── test_generative.py
```

---

## 🤝 Contribuir

Consulta [CONTRIBUTING.md](CONTRIBUTING.md) para el flujo de trabajo y las guías de estilo.

---

## 📄 Licencia

MIT — ver [LICENSE](LICENSE).
