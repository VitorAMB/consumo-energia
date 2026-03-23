# Programa para calcular consumo elétrico
# Autor: Vitor AMB
# Entrada
nome = input("Por gentileza, informe o nome do aparelho:")
potencia_w = float(input("Informe a potência do aparelho em watts (W):"))
tempo_h = float(input("Informe o tempo médio de uso diário em horas:"))
# Processamento 
consumo_mensal = (potencia_w*tempo_h*30)/1000
# Saída
print(f"Aparelho: {nome}")
print(f"Consumo estimado: {consumo_mensal:.2f} kWh/mês")