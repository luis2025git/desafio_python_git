nome = input('Seu nome: ')
idade = int(input('Sua idade: '))
linguagem =  input('Linguagem favorita: ')
ano_atual = 2025
ano_nascimento = ano_atual - idade
print(f'Meu nome: {nome}\nMinha idade: {idade}\nLinguagem favorita: {linguagem}\nMeu ano de nascimento: {ano_nascimento}'.format(nome, idade, linguagem))

