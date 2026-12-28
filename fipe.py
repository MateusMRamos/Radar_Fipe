import requests
import sqlite3

BASE = "https://fipe.parallelum.com.br/api/v2/cars"

def buscar(caminho):
    resposta = requests.get(f"{BASE}/{caminho}", timeout=10)
    resposta.raise_for_status()
    return resposta.json()

def escolher(itens, titulo):
    filtro = input(f"\nFiltrar {titulo} por nome: ").lower()
    achados = [i for i in itens if filtro in i["name"].lower()]
    if not achados:
        print("Nada encontrado, tente de novo.")
        return escolher(itens, titulo)
    for n, item in enumerate(achados, 1):
        print(n, item["name"])
    return achados[int(input("Número: ")) - 1]["code"]

marca = escolher(buscar("brands"), "marca")
modelo = escolher(buscar(f"brands/{marca}/models"), "modelo")
ano = escolher(buscar(f"brands/{marca}/models/{modelo}/years"), "ano")

carro = buscar(f"brands/{marca}/models/{modelo}/years/{ano}")
print(f"\n{carro['brand']} {carro['model']} {carro['modelYear']}")
print(f"Código FIPE: {carro['codeFipe']}")
print(f"Preço: {carro['price']} ({carro['referenceMonth']})")

valor = float(carro["price"].replace("R$", "").replace(".", "").replace(",", ".").strip())

banco = sqlite3.connect("radar.db")
banco.execute("""
    CREATE TABLE IF NOT EXISTS precos (
        codigo_fipe TEXT,
        ano_id TEXT,
        modelo TEXT,
        mes TEXT,
        valor REAL,
        UNIQUE (codigo_fipe, ano_id, mes)
    )
""")
cursor = banco.execute(
    "INSERT OR IGNORE INTO precos VALUES (?, ?, ?, ?, ?)",
    (carro["codeFipe"], ano, carro["model"], carro["referenceMonth"], valor),
)
banco.commit()
banco.close()

print("Preço salvo!" if cursor.rowcount else "Esse mês já estava salvo.")