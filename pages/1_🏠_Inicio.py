import streamlit as st

# Título principal
st.title("⚽ Bienvenido a la App de Lionel Messi")

# Texto introductorio
st.write("Esta es la página de **Inicio**, dedicada a Lionel Andrés Messi Cuccittini, considerado uno de los mejores futbolistas de la historia.")

# Usando formate markdown
st.markdown("""
En esta aplicación podrás encontrar:
- Una breve descripción de Lionel Messi.
- Indicaciones sobre cómo navegar en el menú lateral.
- Accesos rápidos a las secciones principales: Inicio, Estadísticas y Logros.
""")

# Nota informativa
st.info("👉 Usa el menú lateral para moverte entre las secciones.")

# Imagen
st.image(
    "https://cnnespanol.cnn.com/wp-content/uploads/2022/12/221218143136-lionel-messi-world-cup-trophy-kiss-121822-full-169.jpg?quality=100&strip=info",
    caption="Lionel Messi levantando la Copa del Mundo 2022"
)
