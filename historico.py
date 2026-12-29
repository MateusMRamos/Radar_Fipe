import sqlite3
import requests

BASE = "https://fipe.parallelum.com.br/api/v2"

def buscar(caminho, **parametros):
    resposta = requests.get(f"{BASE}/{caminho}", params=parametros, timeout=10)
    resposta.raise_for_status()
    return resposta.json()

banco = sqlite3.connect("radar.db")
codigo, ano = banco.execute(
    "SELECT codigo_fipe, ano_id FROM precos ORDER BY rowid DESC LIMIT 1"
).fetchone()

meses = sorted(buscar("references"), key=lambda m: int(m["code"]))[-3:]
precos = []

for mes in meses:
    try:
        carro = buscar(f"cars/{codigo}/years/{ano}", reference=mes["code"])
    except requests.HTTPError as erro:
        print(f"{mes['month']}: erro {erro.response.status_code}")
        continue
    valor = float(carro["price"].replace("R$", "").replace(".", "").replace(",", ".").strip())
    precos.append(valor)
    print(f"{carro['referenceMonth']}: {carro['price']}")
    banco.execute(
        "INSERT OR IGNORE INTO precos VALUES (?, ?, ?, ?, ?)",
        (codigo, ano, carro["model"], carro["referenceMonth"], valor),
    )

banco.commit()
banco.close()

if len(precos) > 1:
    variacao = (precos[-1] / precos[0] - 1) * 100
    print(f"\nVariação no período: {variacao:+.1f}%")