# Contribuyendo a ML Recommender

¡Gracias por tu interés en contribuir! Este proyecto sigue un flujo de trabajo ligero:

## Cómo contribuir

1. Haz un fork del repositorio.
2. Crea una rama: `git checkout -b feature/nombre-mejora`.
3. Añade pruebas unitarias si el cambio modifica la lógica.
4. Ejecuta `black src tests` y `flake8 src tests` para mantener el estilo.
5. Asegúrate de que todas las pruebas pasan: `pytest`.
6. Haz commit con mensajes claros.
7. Abre un Pull Request describiendo los cambios.

## Estilo de código

- Seguimos PEP 8 con las reglas definidas en `pyproject.toml`.
- Usa docstrings en todas las funciones públicas (formato Google).
- Nombres de funciones y módulos en inglés, mensajes de consola al usuario en español.
- Los secretos (API keys, contraseñas) van **únicamente** en `.env`; nunca en el código.

## Añadir un nuevo dominio de recomendación

1. Crea un módulo `src/recommender/<dominio>.py` con una clase `<Dominio>Recommender`.
2. Expórtalo en `src/recommender/__init__.py`.
3. Añade un loop interactivo en `main.py` y una opción en el menú.
4. Escribe tests en `tests/test_<dominio>.py` con un CSV de ejemplo en `tmp_path`.

## Reporte de problemas

Si encuentras un bug, abre un Issue con:
- Descripción detallada.
- Pasos para reproducirlo.
- Versión de Python, sistema operativo y versiones de las dependencias (`pip freeze`).
