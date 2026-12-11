
'''
frase = 'curso em video pyhton'
dividido = frase.split()
print(dividido[2][3])
'''

#desafio 022
'''
nome = (input('digite seu nome completo: '))

nome_maiu = nome.upper()
nome_minu = nome.lower()
tamanho = len(nome.replace(" ", ""))

print('seu nome em maiusculo é {}'.format(nome_maiu))
print('seu nome em minusculo é {}'.format(nome_minu))
print('seu nome tem {} letras sem espaços'.format(tamanho))
print('seu primeiro nome tem {} letras'.format(nome.find(' ')))
'''


#desafio 23

'''
num = int(input('digite um numero de 0 a 9999: '))

u = num // 1 % 10
d = num // 10 % 10
c = num // 100 % 10
m = num // 1000 % 10

print('o milhar é :{} '.format(u))
print('a centena é:{} '.format(d))
print('a dezena é:{} '.format(c))
print('a unidade é:{} '.format(m))
'''


#desafio 24
'''
cidade = input('digite o nome de uma cidade: ').strip()
print(cidade[:5].upper() == 'SANTO')

'''


#desafio 25

'''
nome = input('digite seu nome: ').strip()
print('seu nome tem Silva: {}'.format('silva' in nome.lower()))
'''


#desafio 26
'''
frase = input('digite uma frase: ').upper().strip()

print('a letra r aparece {} vezes na frase'.format(frase.count('R')))
print('a letra r aparece pela primeira vez na posição {}'.format(frase.find('R')+1))
print('a letra r aparece pela ultima vez na poscição {}'.format(frase.rfind('R')+1))
'''

#desafio 27

'''
n = str(input('digite seu nome inteiro: ')).strip()

nome = n.split()

print('seu primeiro nome é: {}'.format(nome[0]))
print('seu ultimo nome é: {}'.format(nome[len(nome)-1]))
'''

