import re

ESP_CONNECTORS = [
    "pero",
    "sin embargo",
    "no obstante",
    "además",
    "también",
    "porque",
    "ya que",
    "aunque",
    "por lo tanto",
    "así que",
    "en consecuencia",
    "por ejemplo",
    "es decir",
    "en otras palabras",
    "de hecho",
    "en cambio",
    "por otro lado",
    "mientras que",
    "a pesar de",
    "incluso",
    "entonces",
    "luego",
    "finalmente",
    "en resumen",
    "en conclusión",
    "por último",
    "al mismo tiempo",
    "por consiguiente",
    "de todas formas",
    "es más",
    "no solo... sino también",
    "si bien",
    "puesto que",
    "dado que",
    "con el fin de",
    "a menos que",
    "aun cuando",
    "después de",
    "antes de",
    "hasta que",
    "tan pronto como",
    "para empezar",
    "en primer lugar",
    "asimismo",
    "por el contrario",
    "de todos modos",
    "de cualquier manera",
    "sobre todo",
    "especialmente",
    "ante todo",
    "cabe destacar",
    "o sea",
    "tal como",
    "por eso",
]

NON_USEFULL_CHAR = "(){}[],;:.!¿?¡!\\/'"
traslate_table = str.maketrans("", "", NON_USEFULL_CHAR)


def clean_text(text: str) -> str:

    text_without_blank_spaces = " ".join(text.split())
    clean_special_symbols = text_without_blank_spaces.translate(traslate_table)
    to_lower_text = clean_special_symbols.lower()
    text_without_connectors = to_lower_text

    for connector in ESP_CONNECTORS:
        text_without_connectors = re.sub(connector, "", text_without_connectors)

    text_without_connectors

    return text_without_connectors
