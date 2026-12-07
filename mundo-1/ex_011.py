# Exercício Python 011 - Pintando Parede

largura = float(input('Informe a largura da sua parede: '))
altura = float(input('Informe a altura da sua parede: '))

area = largura * altura
tinta = area / 2

print(f'Sua parede tem a dimensão de {largura}x{altura} e sua área é de {area:.2f} m².')
print(f'Para pintar essa parede, você precisará de {tinta:.2f} litros de tinta.')
