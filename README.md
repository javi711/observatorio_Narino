# Observatorio Económico y Social de Nariño

Plataforma Territorial de Inteligencia Económica y Simulación de Políticas para el departamento de Nariño, con sus 13 subregiones y 64 municipios, entre 2005 y 2025. Reúne cifras oficiales del DANE, DNP, MinDefensa, Policía Nacional, MinEducación, MinSalud y UNODC-SIMCI, mapas con los límites oficiales MGN-DANE y modelos estadísticos explicados en lenguaje sencillo. Incluye el asistente virtual Galeras, que responde preguntas sobre el observatorio y sobre la investigación *De la universidad a la informalidad*.

## Pestañas

Inicio, Comparar, Mapas, Parecidos, Ranking, ¿Qué influye?, Econometría, Machine learning, Simulador, Diagnóstico e Investigación. Cada pestaña permite descargar sus datos en Excel o CSV y generar un informe en PDF, excepto Investigación.

## Archivos del repositorio

- `app.py` interfaz web en Streamlit y asistente Galeras
- `nucleo.py` datos oficiales, cálculos, gráficos y textos del observatorio
- `requirements.txt` librerías necesarias
- `conocimiento/` documentos que consulta Galeras para responder
- `.streamlit/config.toml` colores y modo claro de la página

## Despliegue en Streamlit Community Cloud

1. Subir todos los archivos y carpetas a un repositorio de GitHub.
2. En share.streamlit.io crear la app con ese repositorio, la rama `main` y el archivo `app.py`.
3. En Advanced settings, en el cuadro Secrets, agregar la clave de la API de Gemini.

```
GEMINI_API_KEY = "clave"
```

La clave nunca se sube al repositorio. La primera carga tarda uno o dos minutos mientras se instalan las librerías y se descargan la cartografía y los datos.

## Autores

Nataly Viteri, Francisco Javier Lagos y Camilo Linares. Programa de Economía, Facultad de Ciencias Económicas y Administrativas, Universidad de Nariño. Seminario de Investigación Regional, docente Julio Riascos. San Juan de Pasto, 2026.
