# Exercício Python 008 - Conversor de Medidas

metros = float(input('Informe a quantidade a ser convertida em metros: '))
print(f'''

Em dam: {metros / 10:.4f}
Em hm: {metros / 100:.4f}
Em km: {metros / 1000:.4f}
Em dm: {metros * 10:.4f}
Em cm: {metros * 100:.4f}
Em mm: {metros * 1000:.4f}
''')
