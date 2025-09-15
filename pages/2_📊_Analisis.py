import streamlit as st
import pandas as pd

# Título principal
st.title("📊 Estadísticas de Lionel Messi")

# Texto introductorio
st.write("Aquí puedes explorar y visualizar algunos datos destacados de su carrera en diferentes equipos.")

# Dataset de ejemplo
messi_stats = {
    "Año": [2020, 2021, 2022, 2023],
    "Equipo": ["Barcelona", "PSG", "PSG", "Inter Miami"],
    "Goles": [31, 38, 27, 25],
    "Asistencias": [26, 18, 23, 20]
}

df = pd.DataFrame(messi_stats)

# Mostrar tabla
st.subheader("📑 Datos por temporada")
st.dataframe(df)

# Crear nueva columna
df["Participaciones Totales"] = df["Goles"] + df["Asistencias"]

# Gráfico de barras
st.subheader("📈 Goles vs Asistencias")
st.bar_chart(df.set_index("Año")[["Goles", "Asistencias"]])

# Mensaje final
st.success("✅ Estadísticas de Messi cargadas correctamente.")
