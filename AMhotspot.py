
#la linea 4 importa la libreria Streamlit y la abrevia a st 

import streamlit as st

#Esta linea se encarga del titulo de pagina y darle un iocono en la barra de pestañas abiertas

st.set_page_config(
    page_title="AS Web",
    page_icon=":receipt:", 
)

#Este es el logo de mi pagina que aparece en una de las esquinas donde puedes seleccionar las pagina

st.logo(
    "descarga.png",
)

#Este es el listado de paginas que contiene este host, genere una especie de selector y corre las paginas

pg = st.navigation(["Techno Animal.py", "Discogs.py", "Mysterious.py", "Photo Album.py", "About Us.py"])
pg.run()