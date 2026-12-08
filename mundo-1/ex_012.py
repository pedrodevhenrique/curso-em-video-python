# Exercício Python 012 - Calculando Descontos

preco = float(input('Informe o preço do produto: '))
desconto = float(input('Informe o desconto: ').replace(',', '.'))
preco_final = preco - (preco * desconto / 100)

print(f'O valor final desse produto é R$ {preco_final:.2f}.')
