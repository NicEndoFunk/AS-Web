#importa la biblioteca streamlit y la abrevia a st 
import streamlit as st

#una insignia que advierte a los usuarios informen solo si es algo importante , en este caso en verde, junto con un emoji
st.badge("Only if its something important", color="green", icon=":material/arrow_forward_ios:")

#Lo que somos/Contenidos
st.write("""
Hi, we are AS Web a blog post website made by journalists from our college/university that we keep confidential for our privacy
we are composed by 3 members to date we hope more could join to us soon.

What we do is post our ideas, strange ocurrences, share information about things we like and much more, this is a place for everyone,
where you can share your thoughts with us through our email.
""")

#Generador de columnas
col1, col2 = st.columns(2)

#Info de contacto
col1.write("""
Contact:

In case you wanna contact us

+1 (323) 690-2490

as.journal400@gmail.com

twitter: AS Online

Instagram: AS Online
""")

#logo de la pagina
col2.image("ASWEB.png")