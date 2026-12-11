'''
nome = str(input('qual o seu nome: '))
if nome == 'anderson':
    print( 'que nome bonito')
elif nome == 'pedro' or nome == 'maria' or nome == 'paulo':
    print('seu nome é bem popular no brasil')
elif nome in 'ana claudia jessica juliana':
    print ('belo nome feminino')
else:
    print('seu e bem normal.')
print('tenha um bom dia, {}!'.format(nome))
'''


#desafio 36

'''
valor_casa= int(input('qual o valor da casa: '))
salario = int(input('qual o seu salario: '))
anos = int(input('em quantos anos voce vai pagar: '))

prestação = (valor_casa / anos)/12

if prestação > 0.30 * salario:
    print('emprestimo negado')
else:
    print('emprestimo aceito')
    '''

#desafio 37

'''
numero = int(input('digite um numero inteiro: '))
base_conv = int(input('qual sera a base de conversao, ' \
'digite [1] para binario, [2] para octal e [3] para hexadecimal: '))


if base_conv == 1:
    print(bin(base_conv))
elif base_conv == 2:
    print(oct(base_conv))
elif base_conv == 3:
    print(hex(base_conv))
else:
    print('precisa ser um numero de 1 a 3')
    '''


#desafio 38 

'''
num1 = int(input('digite um numero: '))
num2 = int(input('digite outro numero: '))

if num1 > num2:
    print('o primeiro numero é maior que o segundo')
elif num2 > num1:
    print('o segundo numero é maior que o primeiro')
elif num1 == num2:
    print('nao existe valor maior, os dois sao iguais')
else:
    print('só são aceito numeros')
    '''

#desafio 39

'''
ano_nascimento = int(input('digite seu ano de nascimento: '))
ano_atual = 2026
idade = ano_atual - ano_nascimento

if idade < 18:
    print('voce ainda ira se alistar')
    tempo_falta = 18 - idade
    print('e faltam {} anos para se alistar'.format(tempo_falta))
elif idade == 18:
    print('voce se alista esse ano')
elif idade > 18:
    print('ja passou do tempo de voce se alistar')
    tempo_passou = idade - 18
    print('e ja se passou {} anos do prazo'.format(tempo_passou))
'''


#desafio 40

'''
nota1 = float(input('digite a nota 1: '))
nota2 = float(input('digite a nota 2: '))
media = (nota1 + nota2)/2

if media < 5.0:
    print('voce foi reprovado')
elif media >= 5.0 and media <= 6.9:
    print('voce esta de recuperação')
elif media > 7.0:
    print('voce foi aprovado')
else:
    print('so aceitamos numeros de acordo com notas')
'''


#desafio 41

'''
from datetime import date

ano_nascimento = int(input('digite seu ano de nascimento: '))
ano_atual = date.today().year
categoria = ano_atual - ano_nascimento

if categoria <= 9:
    print('voce é da categoria mirim')
elif categoria > 9 and categoria <=14:
    print('voce é da categoria infantil')
elif categoria > 14 and categoria <= 19:
    print('voce é da categoria junior')
elif categoria > 19 and categoria <=20:
    print('voce é da categoria senior')
elif categoria > 20:
    print('voce é da categoria master')
else:
    print('só aceitamos datas de nascimento')
'''

#desafio 42

'''
a = int(input('digite o lado a do triangulo: '))
b = int(input('digite o lado b do triangulo: '))
c = int(input('digite o lado c do triangulo: '))
condição = a + b > c and a + c > b and b +c > a



if condição is True and a == b and b == c:
    print('o triangulo é equilatero')
elif condição is True and a != b and a !=c and b!= c:
    print('o triangulo é escaleno')
else:
    print('o triangulo é isosceles')

'''

#desafio 43

'''
peso = float(input('digite seu peso: '))
altura = float(input('digite sua altura: '))

imc = peso/ (altura * altura) 
if imc < 18.5:
    print('voce esta abaixo do peso')
elif imc >= 18.5 and imc < 25:
    print('voce esta no peso ideal')
elif imc >= 25 and imc < 30:
    print('voce esta com sobrepeso')
elif imc >=30 and imc < 40:
    print('voce esta com obesidade')
else:
    print('voce esta com obesidade morbida')
'''


#desafio 44

'''
valor_produto = int(input('digite o valor do produto: '))
forma_pagamento = int(input('digite a forma de pagamento: \n' \
'[1] À VISTA, DINHEIRO OU CHEQUE (10% DE DESCONTO) \n' \
'[2] Á VISTA NO CARTÃO (5% DE DESCONTO) \n' \
'[3] EM ATÉ 2X NO CARTÃO (PREÇO NORMAL) \n'
'[4] 3X OU MAIS NO CARTÃO (20% DE JUROS) '))

if forma_pagamento == 1:
    valor_final = valor_produto - (valor_produto * 0.10) 
    print ('o valor final do produto ficou em R${}'.format(valor_final))
elif forma_pagamento == 2:
    valor_final = valor_produto - (valor_produto * 0.05) 
    print ('o valor final do produto ficou em R${}'.format(valor_final))
elif forma_pagamento == 3:
    parcela = valor_produto / 2
    print ('o valor final do produto ficou em R${}\n'
           'com duas parcelas de R${}'.format(valor_produto, parcela))
    
elif forma_pagamento == 4:
    valor_final = (valor_produto * 0.20) + valor_produto
    quantas_parcelas = int(input('em quantas vezes: '))
    parcela = valor_final / quantas_parcelas
    print('o valor final do produto ficou em R${}\n'
          'com {} parcelas de R${:.2f}'.format( valor_final,quantas_parcelas, parcela ))
else:
    print('digite o valor correto')
    '''


    #desafio 45

from random import randint
itens = ('pedra', 'papel', 'tesoura')
computador = randint(0,2)
print('''suas opções:
[0] PEDRA
[1] PAPEL
[2] TESOURA''')
jogador = int(input('Qual a sua jogada: '))
print('-=' *11)
print('Computador jogou {}'.format(itens[computador]))
print('jogador jogou {}'.format(itens[jogador]))
print('-=' *11)
if computador == 0: # computador jogou PEDRA
    if jogador == 0:
        print ('EMPATE')
    elif jogador == 1:
        print('JOGADOR VENCE')
    elif jogador == 2:
        print('COMPUTADOR VENCE')
    else:
        print('JOGADA INVALIDA')
elif computador == 1: # computador jogou PAPEL
    if jogador == 0:
        print('COMPUTADOR VENCE')
    elif jogador == 1:
        print('EMPATE')
    elif jogador == 2:
        print('JOGADOR VENCE')
    else:
        print('JOGADA INVALIDA')
elif computador == 2: # computador jogou TESOURA   
    if jogador == 0:
        print('JOGADOR VENCE')
    elif jogador == 1:
        print('COMPUTADOR VENCE')
    elif jogador == 2:
        print('EMPATE')
    else:
        print('JOGADA INVALIDA')
