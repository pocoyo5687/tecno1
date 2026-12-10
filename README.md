# ⚗️ Balance de Masa y Energía · Juego didáctico (Streamlit)

Aplicación interactiva para aprender **balances de materia y energía** de forma visual y con retos.
Basada en el tema *01 Balance de Masa y Energía* (conceptos fundamentales y balances en procesos sin reacción química).

## ¿Qué incluye?

| Módulo | Qué se practica |
|---|---|
| ⚡ Energía | Tipos de energía (juego de emparejar), simulador Ep/Ec, caída libre, retos de cálculo |
| 🔲 Sistemas | Frontera, entorno, sistemas abiertos / cerrados / aislados (constructor interactivo) |
| 🌡️ Propiedades | Intensivas vs extensivas, conversor de temperatura y presión, densidad, caudal másico |
| 🏭 Procesos | Continuo / intermitente / semiintermitente, estacionario / transitorio, físico / químico |
| 🧭 Diagramas de flujo | Ordenar las etapas del yogur, diagrama del benceno con reciclo, PFD |
| ⚖️ Balance de masa | Simulador de *Entrada + Generación − Salida − Consumo = Acumulación*, retos, balanceo de ecuaciones |
| 🔥 Balance de energía | Olla (E1 − E2 = E3), bomba, calentador de agua, retos numéricos |
| 🏆 Examen final | 10 preguntas aleatorias; insignia con 8 o más aciertos |

Sistema de juego: puntos de experiencia (XP), 4 niveles, insignias por módulo y retos numéricos que se regeneran con datos nuevos.

## Ejecutar en local

```bash
git clone https://github.com/<tu-usuario>/<tu-repositorio>.git
cd <tu-repositorio>
python -m venv .venv && source .venv/bin/activate   # En Windows: .venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

## Publicar gratis en Streamlit Community Cloud

1. Sube este proyecto a un repositorio de GitHub.
2. Entra en <https://share.streamlit.io>, pulsa **New app** y elige el repositorio.
3. Archivo principal: `app.py`. Pulsa **Deploy**.

## Estructura

```
app.py            # Interfaz y lógica del juego
content.py        # Bancos de preguntas y contenidos
visuals.py        # Figuras (matplotlib), compartidas con el PDF
generar_pdf.py    # Genera la guía de estudio en PDF
requirements.txt
.streamlit/config.toml
```

## Generar la guía PDF

```bash
python generar_pdf.py        # crea Guia_Balance_Masa_Energia.pdf
```

## Notas didácticas

Algunas cifras de las diapositivas originales se ajustaron para que los ejercicios sean coherentes:
las unidades del caudal másico son kg/s (no m²/s) y los datos del diagrama del benceno se sustituyeron
por valores que cumplen el balance global.
