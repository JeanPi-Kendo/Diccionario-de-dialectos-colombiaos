palabras = {
    "BACANO": "Sinónimo de genial en el dialecto colombiano",
    "GUAYABO": "Resaca, borrachera o para decir que alguien está ebrio",
    "VAINA": "Cosa, situación o asunto",
    "ÑERO": "Amigo de confianza",
    "SAPO": "Alguien chismoso",
    "JARTERA": "Pereza o fastidio",
    "MARICA": "Puede ser un insulto o, a la vez, una manera de decirle a alguien 'bro' o 'amigo'",
    "PAILA": "Mala suerte",
    "CONCHUDO": "Persona abusiva o descarada",
    "PARCE": "Compañero, pana"
}



for i in range(5):
    word = input("Escribe una palabra que no entiendas (¡con mayúsculas!): ")
    
    if word in palabras:
        print(palabras[word])
    else:
        print("Esa palabra no se encuentra en el diccionario.")
