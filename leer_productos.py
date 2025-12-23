import pandas as pd

EXCEL_FILE = "productos.xlsx"


def leer_excel():
    df = pd.read_excel(EXCEL_FILE, header=None)
    return [
        str(x).strip()
        for x in df.fillna("").values.flatten()
        if str(x).strip()
    ]


def permitido_prod1(t):
    allow = [
        "electric forklift",
        "including charger",
        "lead acid battery",
        "load:",
        "lift height",
        "electronic hydraulic",
        "automatic transmission",
        "cast iron counterweight",
        "mast",
        "pneumatic tires",
        "reverse buzzer",
        "working light",
        "rearview",
        "toolbox",
        "battery service life",
        "warranty: 1 year",
        "side shift",
        "voltage transformer",
    ]

    deny = [
        "lpg forklift",
        "nissan",
        "engine",
        "whichever comes first",
    ]

    low = t.lower()
    if any(d in low for d in deny):
        return False
    return any(a in low for a in allow)


WHITELIST_DCQY = [
    "foldable mobile boarding ramp",
    "rated capacity",
    "length:",
    "width:",
    "folded size",
    "adjust range",
    "initial height",
    "own weight",
    "manual style warranty",
]


def permitido_prod4(t):
    return any(w in t.lower() for w in WHITELIST_DCQY)


def extraer():
    filas = leer_excel()
    prod1 = []
    prod4 = []
    estado = None

    for linea in filas:
        low = linea.lower()

        if linea == "VTDD-35":
            estado = "P1"
            continue

        if linea == "SPARE PART":
            estado = None
            continue

        if linea == "DCQY10-1.8":
            estado = "P4"
            continue

        if estado == "P4" and ("quanttiy" in low or "fob" in low):
            estado = None
            continue

        if estado == "P1" and permitido_prod1(linea):
            prod1.append(linea)

        if estado == "P4" and permitido_prod4(linea):
            prod4.append(linea)

    return prod1, prod4


def imprimir(prod1, prod4, filtro):
    def bloque(item, desc, qty, price, es_prod1=False):
        print("ITEM NO:")
        print(item)
        print("DESCRIPTION:")
        for d in desc:
            print(d)

        if es_prod1:
            print("side shift fuction TOTAL AMOUNT: $299.00")
            print("Voltage Transformer (110V, 50/6Hz) TOTAL AMOUNT: $483.00")

        print("QUANTTIY (UNIT):")
        print(qty)
        print("FOB QINGDAO UNIT PRICE PER UNIT:")
        print(price)
        print()

    if filtro == "" or filtro == "VTDD-35":
        bloque("VTDD-35", prod1, "1", "$10.558", es_prod1=True)

    if filtro == "" or filtro == "SPARE PART":
        bloque("", ["SPARE PART lifting cylinder repair kit"], "1", "$21.00")
        bloque("", ["SPARE PART tilt cylinder repair kit"], "1", "$18.00")

    if filtro == "" or filtro == "DCQY10-1.8":
        bloque("DCQY10-1.8", prod4, "1", "$4.050")


if __name__ == "__main__":
    prod1, prod4 = extraer()
    primera = True

    while True:
        if primera:
            filtro = input("Filtrar por ITEM NO (Enter = todos): ").strip()
            primera = False
        else:
            filtro = input(
                "Enter = ver todos | ITEM NO = filtrar | salir = terminar\n> "
            ).strip()

        if filtro.lower() == "salir":
            break

        imprimir(prod1, prod4, filtro)
