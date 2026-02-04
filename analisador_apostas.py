import os

def calcular_probabilidade(vitorias, empates, total_jogos):
    if total_jogos == 0: return 0
    # Cálculo simples de aproveitamento (Vitoria = 3pts, Empate = 1pt)
    pontos_possiveis = total_jogos * 3
    pontos_conquistados = (vitorias * 3) + (empates * 1)
    aproveitamento = (pontos_conquistados / pontos_possiveis) * 100
    return aproveitamento

def sugerir_aposta(probabilidade):
    if probabilidade >= 75: return "🔥 Aposta Forte (Favorito)"
    elif probabilidade >= 50: return "⚖️ Aposta Moderada"
    else: return "⚠️ Risco Alto (Zebra)"

print("--- ⚽ ANALISADOR DE PROBABILIDADES v1.0 ---")
time_nome = input("Nome do time: ")
v = int(input(f"Vitórias do {time_nome} nos últimos jogos: "))
e = int(input(f"Empates do {time_nome} nos últimos jogos: "))
total = int(input("Total de jogos analisados: "))

porcentagem = calcular_probabilidade(v, e, total)
status = sugerir_aposta(porcentagem)

print(f"\n--- RESULTADO DA ANÁLISE ---")
print(f"Time: {time_nome}")
print(f"Aproveitamento: {porcentagem:.2f}%")
print(f"Sugestão: {status}")

