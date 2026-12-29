# Radar FIPE

Acompanha o preço de carros na tabela FIPE: consulta a API, guarda o histórico em SQLite e gera gráficos com Python.

![Gráfico de preço](grafico.png)

## Como rodar

```bash
pip install -r requirements.txt
python fipe.py       # escolhe o carro e salva o preço atual
python historico.py  # busca os últimos 3 meses
python graficos.py   # gera o grafico.png
```

## Tecnologias

Python, SQLite, Matplotlib e a [API FIPE](https://deividfortuna.github.io/fipe/v2) (uso gratuito).

## Próximos passos

- Bot no Telegram com n8n
- Alertas de mudança de preço
- Consultas em linguagem natural com IA
