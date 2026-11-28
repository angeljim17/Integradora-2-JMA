"""
===============================================================
 Program : generar_textos.py
 Author  : Angel Jiménez Morales - A01735807 | Polo Rivera Cortes - A01739901
 Date    : 2026-11-23
===============================================================
Description:
    Genera 10 archivos de texto de muestra por idioma
    (espanol, frances e ingles) para las pruebas de Huffman.
===============================================================
"""

from pathlib import Path

BASE = Path(__file__).resolve().parent / "textos"

ES = [
    "La Ciudad de Mexico es una de las metropolis mas grandes del mundo. Su historia combina el legado de Tenochtitlan con la arquitectura colonial y la modernidad contemporanea. En sus calles conviven mercados tradicionales, museos, universidades y una intensa vida cultural que atrae a millones de visitantes cada anio.",
    "El espanol es una lengua romance hablada por cientos de millones de personas. Su ortografia refleja siglos de evolucion fonetica y gramatical. En America Latina existen variantes regionales que enriquecen el vocabulario, la pronunciacion y las expresiones cotidianas sin impedir la comprension mutua.",
    "La inteligencia artificial transforma la educacion, la medicina y la industria. Los algoritmos de aprendizaje automatico detectan patrones en grandes volumenes de datos. No obstante, su uso responsable exige transparencia, privacidad y evaluacion continua de sesgos para proteger a las personas.",
    "Los volcanes Popocatepetl e Iztaccihuatl forman parte del paisaje del centro de Mexico. Su presencia ha inspirado leyendas, poemas y pinturas. La vigilancia cientifica permite anticipar erupciones y reducir riesgos para las comunidades cercanas a las faldas de ambas montanas.",
    "El agua es un recurso esencial para la vida urbana. En muchas ciudades se implementan campanas de ahorro, reutilizacion y captacion pluvial. La infraestructura hidraulica debe modernizarse para enfrentar sequias, fugas y el crecimiento de la demanda domiciliaria e industrial.",
    "La musica tradicional mexicana incluye sones, jarabes, rancheras y huapangos. Cada region aporta instrumentos, ritmos y letras propias. Conservar este patrimonio implica documentar repertorios, apoyar a interpretes locales y transmitir el conocimiento a nuevas generaciones.",
    "La fisica estudia la materia, la energia, el espacio y el tiempo. Desde la mecanica clasica hasta la relatividad y la mecanica cuantica, sus modelos explican fenomenos naturales con precision creciente. Experimentos y matematicas trabajan juntos para validar teorias.",
    "Leer diariamente mejora el vocabulario, la concentracion y el pensamiento critico. Las bibliotecas publicas ofrecen acceso gratuito a libros, periodicos y recursos digitales. Un habito de lectura sostenido fortalece la capacidad de argumentar y de comprender contextos complejos.",
    "El transporte publico eficiente reduce congestion y contaminacion. Redes de metro, metropolis y autobuses articulados conectan zonas residenciales con centros de empleo. La planificacion urbana debe priorizar seguridad, frecuencia y accesibilidad universal.",
    "La biodiversidad mexicana abarca desiertos, selvas, manglares y arrecifes. Proteger especies endemicas requiere areas naturales, investigacion cientifica y participacion ciudadana. El equilibrio ecologico sostiene servicios ambientales como polinizacion, agua limpia y regulacion climatica.",
]

FR = [
    "Paris attire chaque annee des millions de visiteurs venus admirer ses monuments, ses musees et ses cafes. La Seine traverse la ville et offre des promenades calmes. L'architecture haussmannienne, les jardins publics et la vie culturelle font de la capitale un lieu unique en Europe.",
    "Le francais est une langue romane riche en litterature, en philosophie et en sciences. Ses accents regionaux varient du Quebec a l'Afrique de l'Ouest. Apprendre le francais ouvre l'acces a une tradition intellectuelle ancienne et a une communaute internationale dynamique.",
    "Les Alpes francaises proposent des paysages de montagnes, de lacs et de villages traditionnels. En hiver, les stations de ski accueillent sportifs et familles. En ete, les randonneurs explorent des sentiers fleuris et observent une faune fragile qu'il faut respecter.",
    "La gastronomie francaise celebre le pain, le fromage, le vin et les produits de saison. Chaque region possede des specialites reconnues. Cuisiner avec des ingredients locaux soutient les producteurs et preserve des savoir-faire transmis de generation en generation.",
    "Les sciences informatiques progressent rapidement grace aux algorithmes, aux reseaux et aux donnees. La compression d'information, comme le codage de Huffman, illustre comment la theorie et la pratique se rejoignent pour stocker et transmettre des textes efficacement.",
    "La Revolution francaise a transforme les institutions politiques et les idees de liberte. Ses principes influencent encore les democraties modernes. Etudier cette periode aide a comprendre les droits civiques, la citoyennete et les tensions entre egalite et pouvoir.",
    "Le climat change et impose des adaptations dans l'agriculture, l'energie et les villes. Reduire les emissions, developper les transports propres et proteger les ecosystemes sont des priorites partagees. L'education environnementale prepare les citoyens a des decisions durables.",
    "La litterature francaise compte des auteurs comme Hugo, Camus, Colette et Yourcenar. Leurs oeuvres explorent l'amour, la justice, l'exil et la memoire. Lire ces textes developpe l'empathie et la capacite d'analyser des situations humaines complexes.",
    "Les transports en commun a Lyon, Marseille ou Toulouse facilitent les deplacements quotidiens. Metro, tramway et bus structurents la mobilite urbaine. Une bonne frequence et des correspondances claires ameliorent la qualite de vie des habitants.",
    "La mer Mediterranee borde le sud de la France et offre ports, plages et biodiversite marine. La pollution plastique menace cet equilibre. Des initiatives locales encouragent le recyclage, la peche responsable et la protection des herbiers sous-marins.",
]

EN = [
    "English is a global language used in science, business, aviation and entertainment. Its vocabulary mixes Germanic roots with Latin and French influences. Clear writing depends on precise word choice, coherent structure and careful revision of drafts before publication.",
    "London combines historic landmarks with modern finance districts. Museums, theaters and parks shape daily life for residents and tourists. Public transport connects neighborhoods across the river, while libraries and universities sustain research and lifelong learning.",
    "Computer algorithms solve problems by transforming inputs into useful outputs. Huffman coding builds an optimal prefix tree from symbol frequencies, reducing average bits per character. Reliable implementations must handle encoding, decoding and edge cases with care.",
    "Climate policy requires cooperation among nations, cities and industries. Renewable energy, efficient buildings and cleaner transport lower emissions. Data analysis helps track progress, while public communication builds support for long-term environmental goals.",
    "Public health systems protect communities through vaccination, sanitation and emergency response. Evidence-based medicine evaluates treatments using controlled studies. Accessible information helps people make informed decisions about prevention and care.",
    "Graphs model networks such as roads, social contacts and transit lines. Shortest-path algorithms find efficient routes under travel-time weights. Adding transfer penalties captures real passenger behavior when changing from one metro line to another.",
    "Reading fiction expands imagination and empathy by placing readers inside unfamiliar lives. Nonfiction builds factual knowledge and critical evaluation of sources. A balanced reading habit supports academic success and civic participation.",
    "The industrial revolution reshaped work, cities and technology. Steam power, factories and railways accelerated production and migration. Historical analysis connects those changes to present debates about automation, labor rights and urban planning.",
    "Oceans regulate climate, produce oxygen and feed billions of people. Overfishing and plastic waste endanger marine ecosystems. Conservation science guides marine protected areas and sustainable fishing quotas based on population data.",
    "Software engineering emphasizes testing, documentation and maintainable design. Coding standards improve collaboration by making identifiers and structure predictable. Well-commented functions explain purpose, parameters and return values without stating the obvious.",
]


def generarArchivos():
    """
    Escribe los archivos de texto de muestra por idioma.

    Retorna:
        None
    """
    idiomas = {"es": ES, "fr": FR, "en": EN}
    for lang, textos in idiomas.items():
        carpeta = BASE / lang
        carpeta.mkdir(parents=True, exist_ok=True)
        for i, texto in enumerate(textos, 1):
            # Repeticion amplia para que el payload supere el overhead del encabezado.
            cuerpo = (texto + "\n\n") * 80
            ruta = carpeta / f"{lang}_{i:02d}.txt"
            ruta.write_text(cuerpo, encoding="utf-8")
            print(ruta.name, ruta.stat().st_size)


if __name__ == "__main__":
    generarArchivos()
