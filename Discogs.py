#importa la biblioteca streamlit y la abrevia a st 
import streamlit as st

#Titulo e introduccion 
st.title("Discography")
st.divider()
st.write("""
Techno Animal was a collaborative project formed in London in 1990 by Justin Broadrick (Godflesh, Jesu) and Kevin Martin (The Bug, Ice). The duo became known for fusing electronic experimentation with elements of hip hop, dub, noise, and industrial music, creating a dark and immersive sound that positioned them as key figures in the experimental music scene of the 1990s and early 2000s.

""")


# A partir de aqui todos lo discos la mayo separados en columnas
st.header("[Ghosts](https://www.discogs.com/es/release/68314-Techno-Animal-Ghosts?srsltid=AfmBOoqnB2stgvUhtA_k8cXVKDozVdZaxv49K7qb2Ndwk4mwDqABZDoI)(1991)", divider=True)
col1, col2 = st.columns(2)
#Album cover
col1.image("boq4jtki3zr51.png")
#Contenidos
col2.write("""
Ghosts (1991)
Their debut album, released on Pathological Records, is a dense work of industrial atmospheres, sonic collages, and unsettling textures. It laid the foundation for their experimental approach.
In my opinion ill highly remark the metal influences in this disk, for what ive been able to listen
this disk tries to recreate a kind of "horror" atmosphere through the use of samples and
double kicks on drums.And for my self at least i don´t feel inmersed in it.

This disk is often described as: ominous, mechanical, dark, dense, atmospheric, noisy, mysterious, rhythmic, suspenseful, repetitive, anxious, disturbing, hypnotic, heavy, avant-garde, scary, dissonant, aggressive.
""")
#Audio de ejemplo
col2.audio("Iframe Techno Animal - Ghosts - 02 Walk Then Crawl [i-EUlghylKk].mp3")
#Segundo disco sigue la misma estructura, 2 columnas , imagenes , audio de ejemplo y contenido
st.header("[Re-entry](https://www.discogs.com/es/master/975817-Techno-Animal-Re-Entry?srsltid=AfmBOooATSCJcNUgSPojeA1aKD8WoGBc3T9Ue0FBOngrXOuWpDpfgRDz)(1995-2023)", divider=True)
col1, col2 = st.columns(2)
col1.image("Re-Entry.jpg")
col1.image("a1339817027_10.jpg")
col2.write("""
Re-Entry (1995)
A double album released on Virgin Ambient that solidified their style, moving further into electronic and ambient territories while weaving in dub and hip hop influences. It is often cited as one of their defining works.

This is definetly a piece of media worth of being called a magnus opus when it comes to ambient, i think tracks like "Needle Park" define this album as ominous and sometimes tracks like
"Flight of the Hermaphrodite" give such distopic ambience and with some middle eastern bongo samples, it creates a perfect ambience, in my opinion achieving the ambience that ghosts could have.

The album unfolds across two discs and nearly two hours of music, with long tracks that often exceed 10 minutes. This extended format gives Broadrick and Martin space to sculpt soundscapes that are immersive, oppressive, yet strangely hypnotic.

Dream Machinery(Disc One) leans toward deep ambient and dub-influenced experiments. The beats are sparse, drenched in reverb, and often buried beneath swirls of noise, samples, and low-end bass pulses. The feeling is more atmospheric, almost like a descent into an urban dystopia.

Heavy Lids(Disc Two) introduces heavier rhythmic structures, with more emphasis on distorted beats and industrial grooves. It bridges toward what would later become their hip hop-inflected style, foreshadowing The Brotherhood of the Bomb.

""")
col1.audio("Flight Of The Hermaphrodite (2023 Remaster).mp3")
#Tercer disco sigue la misma estructura solo agregue un video a youtube
st.header("[Techno Animal Versus Reality](https://www.discogs.com/es/master/19421-Techno-Animal-Techno-Animal-Versus-Reality)(1998)", divider=True)
col1, col2 = st.columns(2)
col1.image("R-45016-1373059345-8994.jpg")
col2.write("""
Released in 1998 on Position Chrome, Techno Animal vs. Reality brought together Techno Animal’s oppressive industrial dub with Reality’s aggressive techstep drum & bass. Reality’s tracks hit with rapid-fire breakbeats, while Techno Animal countered with slower, crushing atmospheres, turning the record into a contrast between speed and density. Though little known, it stands as a sharp snapshot of late-’90s underground cross-pollination.

One of the main things i loved from this album (aside from the album cover) its the remixes included on the featured artists like Alec Empire, Porter Ricks, Ui, Tortoise and Spectre. I think this beauty of a feature on the album gives us a taste of how this artists aside from the duo , visualized and heard this songs on their minds , on their own sound.

Some highlithed tracks Demnoid both OG and the Porter Ricks version , Baka the OG specially
represent the album almost as whole , often refered as Illbient, Abstract, Hardcore, Techno.
""")
col1.audio("Techno Animal - Baka.mp3")
col2.audio("Techno Animal - Demonoid.mp3")
col2.video("https://youtu.be/ugNtpe48jEs?si=hWYzNH42g5kgrztP")
col1.image("R-45016-1428531828-8118.jpg")
#Cuarto disco sigue la misma estructura que los primeros 2
st.header("[Symbiotics](https://www.discogs.com/es/master/49518-Porter-Ricks-Techno-Animal-Symbiotics) (1999)", divider=True)
col1, col2 = st.columns(2)
col2.write("""
This recording made in colaboration with Porter Ricks band, its an instrumental album, and i wanna highlight that this disc ain't minimalistic, the benefits beetween this two bands are too remarkable, in one hand we got the heavy sound of Techno
Animal and in the other we got the minimalism of Porter Ricks.

The result is a continuous, immersive soundscape where cavernous basslines, filtered rhythms, and textural detail dominate, blurring the line between industrial dub and Berlin-style techno. Seen as one of Techno Animal’s more restrained yet atmospheric works, Symbiotics stands out as a meeting point of two distinct underground approaches, merging the cold precision of dub techno with the raw density of industrial illbient.

Hydrozoid” (Techno Animal) – One of the heaviest pieces on the record, this track drags Porter Ricks’ minimalist tendencies into a darker zone, layering distorted bass pressure, cavernous echoes, and industrial grit. It’s slow, suffocating, and closer to Techno Animal’s illbient/industrial dub style than to techno.

“Polytoxic 1” (Porter Ricks) – A perfect contrast, this opener shows Porter Ricks reshaping Techno Animal’s density into sleek dub techno pulses. The beat is steady, aquatic, and immersive, emphasizing filtered textures and deep sub-bass, highlighting the duo’s signature “underwater” sound design.
""")
col1.image("R-94333-1316867243.jpg")
col1.image("R-94333-1316867297.jpg")
col1.audio("02 Techno Animal Hydrozoid.mp3")
col1.audio("01 Porter Ricks Polytoxic 1.mp3")
#Quinto disco , sigue la misma estructura que tecno animal versus reality
st.header("[The Brotherhood of the bomb](https://www.discogs.com/es/release/29920114-Techno-Animal-The-Brotherhood-Of-The-Bomb)(2001-2024)", divider=True)
col1, col2 = st.columns(2)
col1.image("R-69584-1219237983.jpg")
col1.image("R-158413-1236160202.jpg")
col1.image("R-29811643-1712731901-4494.jpg")
col1.image("R-158413-1236160188.jpg")
col1.image("R-158413-1236160171.jpg")
col1.image("R-69584-1219238077.jpg")
col1.image("R-69584-1219238066.jpg")
col1.image("R-69584-1234620118.jpg")
col1.image("R-69584-1219238042.jpg")
col1.image("R-69584-1219238028.jpg")

col2.write("""
The Brotherhood of the Bomb by Techno Animal is an album that challenges and envelops the listener from its opening with Cruise Mode 101, where Rubberoom delivers verses over a bass-heavy, textured electronic beat that, in the original 2001 version, creates an almost claustrophobic feeling; the 2023 remaster cleans up the mix, allowing the vocals to emerge clearly without losing the intensity of the low end. Glass Prism Enclosure, featuring Antipop Consortium, retains its glitchy, chaotic character, though now the remaster makes the voices and electronic elements more distinguishable, allowing the abstraction of the track to be perceived with greater definition.
""")
col2.image("R-29920114-1709221616-1679.jpg")

col2.write("""
Hypertension, instrumental and atmospheric, could feel murky in the OG due to saturation, while in the remaster each drone and reverb is heard with precision, increasing tension and sonic depth. In DC-10, Sonic Sum’s voice was buried in the OG’s saturation, but the remaster brings it to the forefront of the beat, balancing the instrumentation and highlighting electronic details. Robosapien and Freefall continue the instrumental exploration with mechanical, dense soundscapes; while the original could feel flat in certain frequency ranges, the remaster adds depth, spatiality, and clarity of textures that were previously lost.

Monoscopic maintains its characteristic abrasiveness and repetition, but the remaster achieves a balance that makes listening less fatiguing and more immersive. Piranha, featuring Toastie Taylor, gains vocal clarity without sacrificing aggressiveness, allowing both rhythm and lyrics to be fully enjoyed. Sub Species, a dark instrumental, demonstrates how layer separation in the remaster lets drones and reverbs stand out, which in the OG were blended into an oppressive wall of sound. We Can Build You, featuring El-P and Vast Aire, stands out in the original for its force, though the vocals were lost in saturation; in the remaster, the voices emerge cleanly, revealing nuances and improving interaction with the instrumentation.
""")

col2.image("R-29811643-1712731900-2040.jpg")

col2.write("""
Blood Money, dense and industrial, gains depth and definition in the remaster, where each effect and drone is heard clearly, whereas the OG could sound flat or muddy. Finally, Hell, featuring dälek, closes the album with a powerful beat and vocals that, in the OG, were merged into the saturation; the remaster balances everything perfectly, letting the voice stand out while the lows hit with control, delivering a devastating yet refined finale.

Overall, the 2001 OG version preserves a rawness, saturation, and chaos that reflect Techno Animal’s experimentation and boldness—ideal for those seeking the pure, abrasive intensity of the original album. The 2023 remaster, meanwhile, respects that brutality while adding clarity, balance, and spatial depth, revealing layers, details, and nuances that could be lost before, turning listening into a more accessible and immersive experience without sacrificing the album’s sonic identity. Both versions complement each other: the OG as a testament to raw, aggressive power, and the remaster as a refined reinterpretation that allows listeners to rediscover the full richness of this experimental classic.
""")

col2.image("R-69584-1219238056.jpg")

col2.write("""
The Brotherhood of the Bomb by Techno Animal is a daring and immersive album that immediately envelops the listener. From the opening track Cruise Mode 101, Rubberoom delivers verses over a bass-heavy, textured electronic beat that, in the original 2001 version, feels almost claustrophobic; the 2023 remaster cleans up the mix, letting the vocals shine without losing the low-end intensity.

Tracks like Glass Prism Enclosure (feat. Antipop Consortium) maintain their glitchy, chaotic character, but the remaster clarifies the vocals and electronics, giving the abstraction more definition. Hypertension, a tense and atmospheric instrumental, gains sonic depth in the remaster, while DC-10 brings Sonic Sum’s previously buried voice to the forefront, balancing beat and electronic textures. Piranha (feat. Toastie Taylor) and We Can Build You (feat. El-P and Vast Aire) are standout tracks where the remaster highlights the vocals and interactions with the dense instrumentation. Finally, Hell (feat. dälek) closes the album powerfully, with vocals and lows finally balanced, making it a devastating and refined conclusion.
""")
col1.audio("Cruise Mode 101 (2023 Remaster).mp3")

col1.write("""
In my opinion, the OG 2001 version captures the raw, abrasive intensity and experimental audacity of Techno Animal, perfect for listeners who crave unfiltered chaos. The 2023 remaster, on the other hand, preserves that power while adding clarity, balance, and depth, making the album more immersive and allowing subtle details to emerge. Both versions complement each other: the OG for raw force, the remaster for refined discovery. Highlight tracks like Cruise Mode 101, Glass Prism Enclosure, Piranha, We Can Build You, and Hell show the album’s range—from claustrophobic intensity to meticulous sonic craftsmanship—making it an essential listen for fans of experimental, industrial-infused hip hop.
""")

col2.video("https://youtu.be/JtxDWaTHeKc?si=ZZt0G7cho-na36bV")
#"Captio del video"
col2.write("""Here's a video released by [Relapse Records](https://www.relapse.com) where you will be able to listen this whole masterpiece , we hope you like it.""")

st.write("""
The Brotherhood of the Bomb by Techno Animal is an album that challenges the listener from the very first moment. Released on September 11, 2001, it coincided with a historic date that partially overshadowed its launch, but over time it has achieved cult classic status. Unlike previous works by Kevin Martin and Justin Broadrick, which were mostly instrumental, this record incorporates vocal collaborations from underground rap artists such as Rubberoom, Antipop Consortium, Rob Sonic, Toastie Taylor, El-P, Vast Aire, and dälek, blending experimental hip-hop with the intensity of industrial sound. The production was extremely experimental: both musicians worked with analog synthesizers, dub mixing techniques, and real-time filter sweeps, dynamically manipulating their console parameters. Martin’s obsession with Dillinja’s basslines and the practice of playing drum and bass records at reduced speed influenced the creation of the album’s dense textures.

The original 2001 version is characterized by its saturation, rawness, and chaos, generating an almost claustrophobic sensation on tracks like Cruise Mode 101 and DC-10. The 2023 remaster allows the vocals to emerge clearly and the electronic elements to be perceived with greater definition, without sacrificing the aggressiveness of the low-end and drones. Tracks like Glass Prism Enclosure and Hypertension now reveal a wealth of nuances that were previously lost, while Piranha and We Can Build You demonstrate how the interplay between vocals and instrumentation becomes sharper and more immersive. The closing track, Hell, powerful and devastating, manages to balance bass and vocals, leaving a refined and memorable finale.

The sound of The Brotherhood of the Bomb uniquely combines hip-hop, dub, industrial noise, and experimental electronics, creating dense, mechanical soundscapes that are sometimes abrasive but always hypnotic. The influence of Martin and Broadrick’s previous projects, such as God and Godflesh, is noticeable in the rawness and density of the textures, while the style fusion inspired contemporary experimental hip-hop and industrial music artists. The 2023 vinyl reissue, besides improving sonic clarity, was presented in a limited two-disc edition with custom colors, solidifying the album as a collector’s item for fans. Both the original and the remaster offer complementary experiences: the former stands out for its raw, unfiltered power, while the latter allows listeners to rediscover the details, nuances, and richness of this experimental classic, confirming the importance of Techno Animal in experimental music and industrial hip-hop.
""")
#logo de la banda
st.image("logo1.png")

