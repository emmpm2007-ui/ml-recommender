# Documentación Técnica – ML Recommender

## Arquitectura general

El proyecto sigue una **arquitectura modular de tres capas**:

1. **Capa de datos** (`MovieRecommender`, `GameRecommender`) — carga los CSV, construye los vectores TF-IDF y la matriz de similitud en el constructor.
2. **Capa generativa** (`generative.py`) — cliente singleton de Gemini que interpreta consultas en lenguaje natural y genera explicaciones.
3. **Capa de presentación** (`main.py`) — bucle CLI interactivo que conecta ambas capas.

```
main.py
  ├── MovieRecommender  ──── TF-IDF → cosine_sim → recommend()
  └── GameRecommender   ──── TF-IDF → cosine_sim + relaxation → recommend_with_relaxation()
          │
          └── generative.py  ──── Gemini API ──── parse_game_query()
                                                ──── extract_movie_title()
                                                ──── generate_explanation()
```

## Módulos

- `generative.py`: Singleton `_model` de `genai.GenerativeModel`. Funciones puras que reciben texto y devuelven texto o estructuras JSON. La clave de API se lee de `.env` con `python-dotenv`; si no existe lanza `EnvironmentError` con mensaje claro.
- `movie.py`: `MovieRecommender` — recibe la ruta al CSV en el constructor. `_preprocess()` convierte la columna `genres` (separada por `|`) en una cadena de palabras. `_build_model()` ajusta `TfidfVectorizer` y precalcula la matriz NxN completa. `recommend()` ordena la fila del ítem consultado y devuelve los N más similares.
- `game.py`: `GameRecommender` — igual que `MovieRecommender` pero combina cuatro columnas como features. `recommend_with_relaxation()` delega la interpretación de la consulta a `parse_game_query()`, localiza el juego de referencia (con búsqueda flexible por `str.contains`), y aplica un bonus multiplicativo a los géneros relajantes antes de reordenar.
- `main.py`: Punto de entrada. `run_movies()` y `run_games()` son bucles independientes; `main()` solo despacha entre ellos.

## Algoritmo de recomendación por contenido

**TF-IDF + Cosine Similarity** (sklearn):

```
features_str  →  TfidfVectorizer  →  tfidf_matrix (N × vocab)
tfidf_matrix  →  cosine_similarity  →  sim_matrix (N × N)

recommend(title):
    idx = title_to_idx[title]
    scores = sorted(sim_matrix[idx], descending)
    return top-N títulos (excluyendo el propio)
```

La matriz completa se precalcula una sola vez en el constructor. Para datasets de hasta ~100 K filas el consumo de RAM es aceptable; para datasets mayores se puede usar `cosine_similarity(row, tfidf_matrix)` bajo demanda.

## Modo relajación (GameRecommender)

Tras obtener los scores de similitud base, se aplica un bonus multiplicativo:

```
final_score = cosine_sim * (1 + bonus)
bonus = 0.4  si genre ∈ {Simulation, Casual, Puzzle, Adventure, Strategy, Sports}
bonus = 0.0  en otro caso
```

Esto re-ordena los resultados sin descartar ningún juego; los géneros intensos simplemente quedan más abajo.

## Gestión de la API Key

La clave se carga exclusivamente desde la variable de entorno `GEMINI_API_KEY` usando `python-dotenv`. El modelo Gemini se inicializa de forma **lazy** (primer uso) mediante el singleton `_model`. Esto permite importar el módulo en tests sin que se dispare ninguna llamada a la API.

## Tests

Los tests en `tests/` son completamente **offline**: todas las llamadas a Gemini se interceptan con `unittest.mock.patch` sobre `src.recommender.generative._model_instance`. Los datasets se crean en `tmp_path` (fixture de pytest) con DataFrames mínimos de 5 filas.

Cobertura por módulo:

| Módulo | Tests |
|---|---|
| `movie.py` | Recomendaciones, exclusión del título consultado, fallback sin columna `genres`, respeto de `top_n` |
| `game.py` | Similitud básica, exclusión del título, modo relajación con mock, consulta sin juego de referencia |
| `generative.py` | Explicación, título de película, parsing de JSON de juegos, fallback por excepción de API |

## Próximos pasos

- Recomendación colaborativa (filtrado por usuario con ratings de MovieLens).
- Interfaz web con FastAPI + Jinja2.
- Caché de embeddings para evitar recalcular la matriz en cada inicio.
- Soporte para más dominios (series, libros).
