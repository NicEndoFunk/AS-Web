#importa la biblioteca streamlit y la abrevia a st 
import streamlit as st

#una insignia que invita a los usuarios a mandar fotos, en este caso en rojo, junto con un emoji
st.badge("Send us your best photos", color="red", icon=":material/arrow_forward_ios:")

#Titulo que fotos de nuestros seguidores/lectores
st.title("Photos from our followers")

#Genera 3 columnas para mejor diseño
col1, col2, col3 = st.columns(3)

#Imagenes junto a pies de foto
col1.image("a85c9248-4d73-4ba1-8653-5411bb5056e5.jpg", caption=("Winter is here!"))
col2.image("d663bc44-96e5-4a6a-bf54-df6728497576.jpg")
col3.image("635635dc-f832-4356-9a60-4a58973c5b58.jpg", caption=("What beautiful night"))
col1.image("98f2083e-67e2-4081-abcf-a84495132c45.jpg")
col2.image("FEAC9A62-B114-4020-A897-B53F85442768.jpg", caption=("Haha funny!"))
col3.image("1f5d8d08-3608-4607-81ed-c57ce2e67c66.jpg")
col1.image("de225d7a-25b1-4b3b-95f3-06f4b5c4df87.jpg", caption=("Home sweet home"))
col2.image("2FED74C1-E238-45A2-980E-45E38814D2DC.jpg")
col3.image("IMG_5564.PNG")
col1.image("8c1ce501-62b7-4626-ab5d-4f68f37af9ab.jpg")
col2.image("0d44e936-9503-4ae7-8bb1-1cb00838e51c.jpg")
col3.image("7a770b6c-74d9-499a-aef9-337ac8263693.jpg")
col1.image("5df77ad9-e6c7-4c02-a178-cb1e9eb0e6b9.jpg")
col2.image("IMG_6002.png")
col3.image("IMG_5996.png")
col1.image("edf9c9c4-2829-4f5d-9b11-a80bdf65fd3d.jpg")
col2.image("98f2083e-67e2-4081-abcf-a84495132c45.jpg")
col3.image("IMG_5636.png")
col1.image("20221217_060118.jpg", caption=("Death Grips show yepee!!!"))
col2.image("IMG_5284.png")
col3.image("IMG_5285.png")
col1.image("IMG_5286.png", caption=("i found Jpegmafia hehe jk"))
col2.image("IMG_5287.png")
col3.image("Yes king.jpg")
col1.image("8f1a8b38-ddad-485b-8bd3-6ef8f96ca5ae.jpg")
col2.image("7d31a07d-97cb-46d6-9b33-342ae21cfd71.jpg")
col3.image("4f356ce2-d9f1-40ee-a11b-54426ecbef3b.jpg")
col1.image("b4cef49a-bcc6-4719-a769-586ca10f7a20.jpg")
col2.image("49b2d525-e58a-4773-b59f-74a812278605.jpg")
col3.image("716e1710-0e9e-437a-b636-223b27ba628b.jpg")
col1.image("c0171f52-019a-4ac1-9ea4-b4402d03b2c9-2.jpg")
col2.image("9da2a23f-09aa-419b-bd3c-070b5a1d48d0.jpg")
col3.image("4e5ddbf6-f1b3-481b-be34-0a4757a1976f.jpg")
col3.image("f1939bd2-fda0-42b1-a51c-34c630084931.jpg")
