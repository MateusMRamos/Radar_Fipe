import sqlite3
import matplotlib.pyplot as plt

MESES = ["janeiro", "fevereiro", "março", "abril", "maio", "junho",
         "julho", "agosto", "setembro", "outubro", "novembro", "dezembro"]

def ordem(linha):
    texto = linha[0].strip().replace(" de ", "/")
    nome, ano = texto.split("/")
    return int(ano), MESES.index(nome.lower())

banco = sqlite3.connect("radar.db")
codigo, ano_id, modelo = banco.execute(
    "SELECT codigo_fipe, ano_id, modelo FROM precos ORDER BY rowid DESC LIMIT 1"
).fetchone()
linhas = banco.execute(
    "SELECT mes, valor FROM precos WHERE codigo_fipe = ? AND ano_id = ?",
    (codigo, ano_id),
).fetchall()
banco.close()

linhas.sort(key=ordem)
meses = [mes for mes, valor in linhas]
valores = [valor for mes, valor in linhas]

plt.figure(figsize=(9, 5))
plt.plot(meses, valores, marker="o")
plt.title(f"{modelo} ({ano_id.split('-')[0]})")
plt.ylabel("Preço FIPE (R$)")
plt.grid(True)
plt.tight_layout()
plt.savefig("grafico.png")
print("Gráfico salvo em grafico.png")