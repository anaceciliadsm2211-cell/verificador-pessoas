# Entrada de dados
numero_de_alunos = int(input("Digite a quantidade de alunos: "))
numero_de_monitores = int(input("Digite a quantidade de monitores: "))
numero_de_professores = 8

# Definição das variáveis
total_pessoas = numero_de_alunos + numero_de_monitores + numero_de_professores
capacidade_maxima = 30

# Mensagens
resposta_positiva = "Sim, pode ir!"
resposta_negativa = "Não pode ir!"

# Verificação da capacidade máxima (30 pessoas)
if total_pessoas <= capacidade_maxima:
    print(resposta_positiva)
    print(f"Total de pessoas: {total_pessoas}")
else:
    print(resposta_negativa)
    print(f"Total de pessoas: {total_pessoas} (máximo permitido: {capacidade_maxima})")