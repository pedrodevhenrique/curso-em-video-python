# Exercício Python 004 - Dissecando uma Variável

texto = input('Informe um texto: ')
print(f'''
Contém apenas números? {texto.isnumeric()}
Contém apenas letras? {texto.isalpha()}
Contém apenas espaços? {texto.isspace()}
Contém apenas letras minúsculas? {texto.islower()}
Contém apenas letras maiúsculas? {texto.isupper()}
Contém apenas letras e números? {texto.isalnum()}
Contém apenas dígitos decimais? {texto.isdecimal()}
Qual é o seu tipo? {type(texto)}
''')
