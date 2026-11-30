# Mapa de mi carrera

App para ver tu carrera de un vistazo: cuánto llevás, qué te falta, en qué orden rendir y cuándo te recibís.
Subí tus documentos (PDF, fotos, Word, Excel o texto) o cargá tus materias a mano.

Todo se procesa en el navegador de cada estudiante: los archivos no se suben al servidor y no se usa IA.

## Archivos

- `streamlit_app.py`: muestra la app a pantalla completa.
- `mapa-de-mi-carrera.html`: la app completa.
- `requirements.txt` y `.streamlit/config.toml`: dependencias y colores.

## Publicar en Streamlit Community Cloud

1. Subí esta carpeta a un repositorio de GitHub (incluida la carpeta `.streamlit`).
2. Entrá a https://share.streamlit.io y tocá **Create app**.
3. Elegí el repositorio y la rama, y en *Main file path* poné `streamlit_app.py`.
4. Tocá **Deploy**.

Para actualizar la app, reemplazá `mapa-de-mi-carrera.html` en el repo: Streamlit se actualiza solo.

## Probar en tu computadora

```
pip install -r requirements.txt
streamlit run streamlit_app.py
```
