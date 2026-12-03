import csv
import random
from datetime import datetime, timedelta

random.seed(42)

canais = ["App - PIX", "Cartão Virtual", "Cartão Físico", "Internet Banking"]
pesos_canais = [0.40, 0.30, 0.20, 0.10]
motivos = ["Velocidade de tentativas", "Dispositivo novo", "Valor atípico", "Geolocalização divergente", "Sem alerta"]

inicio = datetime(2026, 10, 1)
registros = []

for i in range(1, 25001):
    canal = random.choices(canais, weights=pesos_canais)[0]
    dias = random.randint(0, 59)
    
    # Concentra ataques na madrugada (00h as 04h)
    is_fraude = 1 if random.random() < 0.032 else 0
    if is_fraude:
        hora = random.choices([0, 1, 2, 3, 4, 14, 22], weights=[0.20, 0.25, 0.25, 0.15, 0.05, 0.05, 0.05])[0]
        valor = round(random.uniform(450.0, 4800.0), 2)
        score_risco = random.randint(65, 99)
        motivo = random.choice(motivos[:-1])
    else:
        hora = random.randint(6, 23)
        valor = round(random.uniform(15.0, 1200.0), 2)
        score_risco = random.randint(1, 78)
        motivo = random.choice(motivos[:-1]) if score_risco >= 70 else "Sem alerta"

    data_hora = inicio + timedelta(days=dias, hours=hora, minutes=random.randint(0, 59))
    status_regra = "Bloqueado" if score_risco >= 75 else "Aprovado"

    registros.append([
        f"TXN{i:06d}",
        data_hora.strftime("%Y-%m-%d"),
        data_hora.strftime("%H:%M:%S"),
        hora,
        data_hora.strftime("%A"),
        canal,
        valor,
        score_risco,
        status_regra,
        motivo,
        is_fraude
    ])

with open("transacoes_bancarias.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow([
        "id_transacao", "data", "hora_exata", "hora", "dia_semana",
        "canal", "valor", "score_risco", "status_regra", "motivo_alerta", "flag_fraude"
    ])
    writer.writerows(registros)

print("Base transacoes_bancarias.csv gerada com sucesso!")