#!/bin/python3
# -*- coding: utf-8 -*-

"""
==============================================================================
                          TE QUIERO EN 100 IDIOMAS
               ASCII Art estilo "BIG" - Cambia cada segundo

   Requisitos: pip install pyfiglet colorama
   Uso: python te_quiero.py y luego presiona la tecla enter para comenzar
   Consejo: puedes utilizar OBS Studio para grabar la pantalla
==============================================================================
"""

# Configuraciones:
NOMBRE_DE_LA_QUE_TE_GUSTA = "Mi amor" # Cambia esto wey
TIEMPO_ESPERA = 1 # Recomendable 1, pero puedes hacerlo mas rapido o mas lento. es el tiempo entre un te quiero y otro
FRASE_FINAL = """
Entre todas las palabras que existen,
mi favorita siempre será tu nombre.

Entre todos los lugares del mundo,
mi favorito será donde estés tú.

Entre todos los sueños que podría tener,
el más bonito es compartir la vida contigo.

Y entre todos los idiomas que aprendí hoy,
mi frase favorita sigue siendo:
te quiero.
""" # Un poema que se muestra en el final


import os
import time
import sys
from pyfiglet import Figlet
from colorama import Fore, Back, Style, init


def presiona_tecla():
    input()

# Inicializar colorama
init(autoreset=True)

# DICCIONARIO: "Te quiero" en 100 idiomas (SOLO CARACTERES LATIN PARA SER ASCII-FRIENDLY)
idiomas_datos = {
    1: ("Español", "Te quiero"),
    2: ("Ingles", "I love you"),
    3: ("Frances", "Je t'aime"),
    4: ("Aleman", "Ich liebe dich"),
    5: ("Italiano", "Ti amo"),
    6: ("Portugues", "Eu te amo"),
    7: ("Ruso", "Ya tebya liublyu"),
    8: ("Japones", "Ai shite imasu"),
    9: ("Chino", "Wo ai ni"),
    10: ("Coreano", "Saranghae"),
    11: ("Arabe", "Ana Ohibok"),
    12: ("Hebreo", "Ani ohev otcha"),
    13: ("Turco", "Seni seviyorum"),
    14: ("Griego", "S'agapo"),
    15: ("Sueco", "Jag alskar dig"),
    16: ("Noruego", "Jeg elsker deg"),
    17: ("Danes", "Jeg elsker dig"),
    18: ("Holandes", "Ik hou van je"),
    19: ("Polaco", "Kocham cie"),
    20: ("Checo", "Miluji te"),
    21: ("Hungaro", "Szeretlek"),
    22: ("Rumano", "Te iubesc"),
    23: ("Bulgaro", "Obitchahm te"),
    24: ("Serbio", "Volim te"),
    25: ("Croata", "Volim te"),
    26: ("Eslovaco", "Milujem ta"),
    27: ("Esloveno", "Ljubim te"),
    28: ("Ucraniano", "Ya tebe lyublyu"),
    29: ("Lituano", "As tave myliu"),
    30: ("Leton", "Es tevi milu"),
    31: ("Estonio", "Ma armastan sind"),
    32: ("Finlandes", "Rakastan sinua"),
    33: ("Islandes", "Eg elska thig"),
    34: ("Catalan", "T'estimo"),
    35: ("Gallego", "Querote"),
    36: ("Esperanto", "Mi amas vin"),
    37: ("Suajili", "Nakupenda"),
    38: ("Afrikaans", "Ek hou van jou"),
    39: ("Zulu", "Ngiyakuthanda"),
    40: ("Xhosa", "Ndikuthanda"),
    41: ("Sotho", "Ke a go rata"),
    42: ("Tailandes", "Khun rak chan"),
    43: ("Vietnamita", "Anh yeu em"),
    44: ("Birmano", "Chit pa de"),
    45: ("Camboyano", "Bon sne ang"),
    46: ("Laosiano", "Khoy hop chan"),
    47: ("Mongol", "Bi cham daasyn hairtai"),
    48: ("Nepali", "Ma tumse pyar karta hoon"),
    49: ("Hindi", "Main tumhe pyar karta hoon"),
    50: ("Bengali", "Ami tomake bhalobasi"),
    51: ("Punjabi", "Main tuhanu pyar karda han"),
    52: ("Gujarati", "Hu tame prem karu chu"),
    53: ("Marathi", "Mi tumhas prem karto"),
    54: ("Tamil", "Naan unnai anaikiren"),
    55: ("Telugu", "Nenu ninnunu premistanu"),
    56: ("Kannada", "Nanu ninnannu premasuththene"),
    57: ("Malayalam", "Njan ninne snehavukkunnu"),
    58: ("Urdu", "Main tumse mohabbat karta hoon"),
    59: ("Farsi", "Man toro dust daram"),
    60: ("Kurdo", "Ez te hezkim"),
    61: ("Pashto", "Zah sta sra meena laram"),
    62: ("Turcomano", "Men seni sevyarin"),
    63: ("Kazajo", "Men seni suyemyin"),
    64: ("Kirguiz", "Men seni suyom"),
    65: ("Tayiko", "Man turo dost medaram"),
    66: ("Uzbeko", "Men seni sevaman"),
    67: ("Azerbayano", "Men seni sevirem"),
    68: ("Georgiano", "Me shenikvareba"),
    69: ("Armenio", "Yes kez ser em"),
    70: ("Malayo", "Saya cinta kepada Anda"),
    71: ("Indonesio", "Saya cinta padamu"),
    72: ("Tagalo", "Mahal kita"),
    73: ("Hawaiano", "Aloha wau ia oe"),
    74: ("Samoano", "Ou te alofa ia te oe"),
    75: ("Tongano", "Ou te ofa ia koe"),
    76: ("Fiyiano", "Au domou iko"),
    77: ("Maori", "E aroha ana au ki a koe"),
    78: ("Gaelico Irlandes", "Gra dom thu"),
    79: ("Gaelico Escoces", "Tha graidh agam dhut"),
    80: ("Gales", "Rwy'n dy garu di"),
    81: ("Breton", "Karantez din"),
    82: ("Cornualles", "My a'th kara"),
    83: ("Manes", "Seq graih aym dhyt"),
    84: ("Frison", "Ik hald fan dy"),
    85: ("Occitano", "Te preni"),
    86: ("Provenzal", "T'amo"),
    87: ("Romansh", "Jau t'amo"),
    88: ("Friulano", "Ti amo"),
    89: ("Dalmata", "Ta te amo"),
    90: ("Vasco", "Maite zaitut"),
    91: ("Aleman Austriaco", "Ich liebe dich"),
    92: ("Aleman Suizo", "Ich liebe dich"),
    93: ("Italiano Suizo", "Ti amo"),
    94: ("Portugues Brasilero", "Eu te amo"),
    95: ("Portugues Europeo", "Eu te amo"),
    96: ("Espanol Latino", "Te quiero"),
    97: ("Espanol Europeo", "Te quiero"),
    98: ("Ingles Britanico", "I love you"),
    99: ("Ingles Americano", "I love you"),
    100: ("Ingles Australiano", "I love you"),
}

# 🎨 PALETA DE COLORES
colores = [
    Fore.RED,
    Fore.MAGENTA,
    Fore.CYAN,
    Fore.GREEN,
    Fore.YELLOW,
    Fore.LIGHTRED_EX,
    Fore.LIGHTMAGENTA_EX,
    Fore.LIGHTCYAN_EX,
    Fore.LIGHTGREEN_EX,
    Fore.LIGHTYELLOW_EX,
]

def limpiar_pantalla():
    os.system('cls' if os.name == 'nt' else 'clear')

def generar_ascii_big(texto):
    try:
        fig = Figlet(font='big')
        return fig.renderText(texto)
    except Exception as e:
        print(f"Error generando ASCII: {e}")
        return texto

def obtener_color(indice):
    return colores[indice % len(colores)]

def mostrar_intro():
    limpiar_pantalla()

    intro_ascii = generar_ascii_big(NOMBRE_DE_LA_QUE_TE_GUSTA)

    print(Fore.RED + "╔" + "═" * 98 + "╗")
    print("║" + "Para ti ❤️".center(98) + "║")
    print("║" + "Te quiero en 100 idiomas".center(98) + "║")
    print("╚" + "═" * 98 + "╝")
    print()
    print(Fore.LIGHTMAGENTA_EX + intro_ascii)
    print()
    print(Fore.YELLOW + "")
    print()
    
    time.sleep(3)

def animar_idiomas():
    try:
        for indice in range(1, 101):
            limpiar_pantalla()
            
            idioma, expresion = idiomas_datos[indice]
            color = obtener_color(indice)
            
            # Generar ASCII art con fuente BIG
            ascii_art = generar_ascii_big(expresion)
            
            # Mostrar número de idioma y nombre
            print(Fore.CYAN + f"[{indice:03d}/100] {idioma.upper()}".center(100))
            print(Fore.WHITE + "═" * 100)
            print()
            
            # Mostrar ASCII art con color
            print(color + ascii_art)
            
            print(Fore.WHITE + "═" * 100)
            
            # Esperar 1 segundo
            time.sleep(TIEMPO_ESPERA)
        
        # Despues de terminar la vuelta
        mostrar_despedida()
    
    except KeyboardInterrupt:
        mostrar_despedida()
        sys.exit(0)

def mostrar_despedida():
    limpiar_pantalla()

    despedida_ascii = generar_ascii_big(NOMBRE_DE_LA_QUE_TE_GUSTA)

    print(Fore.RED + despedida_ascii)
    print()

    print("╔" + "═" * 98 + "╗")

    for linea in FRASE_FINAL.strip().splitlines():
        print("║" + linea.center(98) + "║")

    print("╚" + "═" * 98 + "╝")
    print()

def main():
    limpiar_pantalla()
    mostrar_intro()
    presiona_tecla()
    animar_idiomas()

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        limpiar_pantalla()
        print(Fore.RED + f"❌ Error: {e}")
        print(Fore.YELLOW + "Ejecuta: pip install pyfiglet colorama")
        sys.exit(1)
