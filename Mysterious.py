#importa la biblioteca streamlit y la abrevia a st 
import streamlit as st

#una insignia que manda a los usuarios a estar atentos, en este caso en verde, junto con un emoji
st.badge("Stay Tuned", color="green", icon=":material/arrow_forward_ios:")
#Titulo con un divisor propio
st.header("Mysterious Contact", divider=True)
#Contenido
st.write("""
Hello Folks! today in another edition of ASWeb were talking about some mystireous email we got from someone we will keep anonimous, just
to save him some unnessesary attention. So this email had some stuff that for me and my team felt kinda disturbing, but we chose to talk
about it because we saw some sort of link to a page, it was called [AM Web](https://nicendofunk.github.io/AMweb/?fbclid=PAZXh0bgNhZW0CMTEAAaeO5P0pGtvxxlGc6ir_exQ-Fl2aiW-XPwPCPPdGDxgnbu8y0Exk76PN_b7lYw_aem_WjLduFwNgBFRUr-9A-7a3Q) we don't if its inspired of us or what it means
but we just dont know by the time we post this edition, stay tuned for more information regarding this subject.
""")
#imagen
st.image("email.png")
#Conmtenidos
st.write("Aside from this he attached a gif, a gif that show a hammer on armrests of a couch with the camera slowly aproaching to it until it shows only the hammer, kinda disturbing and little weird, if u have more information about this, please don't hesitate on sharing all you know with us.")
#Gif que venia con la otra imagen
st.image("ham_1.gif")
