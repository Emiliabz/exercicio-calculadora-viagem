  Exercício 9: Calculadora de Gastos de Viagem  # 1ª função: Custo do Hotel
def gasto_hotel(dias):
    return dias * 150

# 2ª função: Custo da Gasolina (Ida e Volta)
def gasto_gasolina(cidade):
    distancias = {'Salvador': 850, 'Fortaleza': 800, 'Natal': 300, 'Aracaju': 550}
    distancia_total = distancias[cidade] * 2  # Ida e volta
    consumo = 14
    preco_gasolina = 5
    gasto = (distancia_total / consumo) * preco_gasolina
    return gasto

# 3ª função: Gastos com Passeio e Alimentação
def gasto_passeio(cidade, dias):
    # Índices: Salvador=0, Fortaleza=1, Natal=2, Aracaju=3
    custos_diarios = {'Salvador': 200, 'Fortaleza': 400, 'Natal': 250, 'Aracaju': 300}
    return custos_diarios[cidade] * dias

# Simulação: 3 dias para Salvador
cidade_escolhida = "Salvador"
dias_viagem = 3

total_hotel = gasto_hotel(dias_viagem)
total_gasolina = gasto_gasolina(cidade_escolhida)
total_passeio = gasto_passeio(cidade_escolhida, dias_viagem)

gastos_totais = total_hotel + total_gasolina + total_passeio

print(f"Com base nos gastos definidos, uma viagem de {dias_viagem} dias para {cidade_escolhida} "
      f"saindo de Recife custaria {gastos_totais:.2f} reais")