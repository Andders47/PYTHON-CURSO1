'''
n1 = float(input('digite a primeira nota: '))
n2 = float(input('digite a segunda nota: '))
m = (n1+n2)/2
print('a sua media foi {:.1f}'.format(m))
if m >= 6.0:
    print('sua media foi boa! PARABENS!')
else:
    print('sua media foi ruim! estude mais!')
'''


#desafio 28

'''
import random
print('O computador esta pensando em um numero de 0 a 5...')
num = int(input('advinhe o numero escolhido: '))
lista = [0,1,2,3,4,5]
sorteado = random.choice(lista)

print('o numero escolhido pelo computador foi: {}'.format(sorteado))

if num == sorteado:
    print('PARABENS, voce acertou o numero')
else:
    print('voce errou o numero, o escolhido era: {}'.format(sorteado))
    '''


#desafio 29

'''
velocidade_carro = float(input('digite a velocidade que o carro estava: '))
velocidade_maxima = 80.0
multa = (velocidade_carro - 80) * 7

if velocidade_carro > velocidade_maxima:
    print('voce foi multado, devera pagar R${:.2f}'.format(multa))
else:
    print('o carro estava na velocidade permitida')
'''

#deafio 30

'''
numero = int(input('digite um numero: '))
if numero % 2 == 0:
    print('o numero é par')
else:
    print('o numero é impar')
'''


#desafio 31

'''
distancia = int(input('digite a distancia da viagem em km: '))
if distancia <= 200:
    preco_passagem = distancia * 0.50
    print('a passagem fica:  R${}'.format(preco_passagem))
else:
    preco_passagem = distancia * 0.45
    print('a passagem fica:  R${}'.format(preco_passagem))
print('BOA VIAGEM!')
'''

#desafio 32

'''
ano = int(input('digite um ano e direi se o mesmo é bissexto ou não: '))


if ano % 4 == 0:
    print('o ano {} é bissexto'.format(ano))
else:
    print('o ano {} não é bissexto'.format(ano))
'''


#desafio 33

'''
num1 = int(input('digite um numero: '))
num2 = int(input('digite outro numero: '))
num3 = int(input('digite mais um numero: '))
lista = [num1, num2, num3]

maior_num = max(lista)
menor_num = min(lista)

print('o maior numero entre os tres é: {}'.format(maior_num))
print('o menor numero entre os tres é: {}'.format(menor_num))
'''


#desafio 34

'''
salario = float(input('digite seu salario: '))

if salario > 1250.00:
    novo_salario = (salario * 0.10) + salario
    print('seu salario agora é: {}'.format(novo_salario))
else:
    novo_salario = (salario * 0.15) + salario
    print('seu salario agora é: {}'.format(novo_salario))
    '''


#desafio 35

'''
a = int(input('digite o lado a do triangulo: '))
b = int(input('digite o lado b do triangulo: '))
c = int(input('digite o lado c do triangulo: '))
condição = a + b > c and a + c >b and b +c > a

if condição:
    print('os seus lados formam um triangulo')

else:
    print('os seus lados nao formam um triangulo')
    '''


