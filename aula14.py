
'''
n=1 
par = impar  = 0
while n != 0:
    n = int(input('digite um valor: '))
    if n != 0:
        if n %2 == 0:
            par += 1
        else:
            impar += 1
print('voce digitou {} numeros pares e {} numeros impares'.format(par,impar))

'''

#desafio 57

'''
sexo = 0
while sexo != 'M' and sexo != 'F':
    sexo = input('por favor digite seu sexo [M ou F]: ')
    if sexo == 'F':
        print('voce é uma mulher')
    if sexo == 'M':
        print('voce é um homem')
    '''


#desafio 58 


import random
print('O computador esta pensando em um numero de 0 a 10...')
tentativas = 0
lista = [0,1,2,3,4,5,6,7,8,9,10]
sorteado = random.choice(lista)
num = 0
while num != sorteado:   
    num = int(input('digite o numero que voce acha que o computador escolheu: '))
    if num < sorteado:
        print('mais...tente mais uma vez.')
    if num > sorteado:
        print('menos...tente mais uma vez')
    tentativas += 1
print('voce acertou, o numero era o {}\n' \
'e voce precisou de {} palpites'.format(sorteado, tentativas))



#deafio 59

'''
num1 = int(input('digite um valor: '))
num2 = int(input('digite outro valor: '))

print('[1]SOMAR\n' \
'[2]MULTIPLICAR\n' \
'[3]MAIOR\n' \
'[4]NOVOS NUMEROS\n' \
'[5]SAIR DO PROGRAMA\n')
opção = 0
while opção != 5:
    print('[1]SOMAR\n' \
    '[2]MULTIPLICAR\n' \
    '[3]MAIOR\n' \
    '[4]NOVOS NUMEROS\n' \
    '[5]SAIR DO PROGRAMA\n')
    opção = int(input('qual opção voce escolhe: '))
    if opção == 1:
        soma = num1 + num2
        print('a soma dos dois numeros deu: {}'.format(soma))
    elif opção == 2:
        multiplicação = num1 * num2
        print('a multiplicação dos dois numeros deu: {}'.format(multiplicação))
    elif opção == 3:
        if num1 > num2:
            print('o numero {} é maior que o numero {}'.format(num1,num2))
        if num2 > num1:
            print('o numero {} é maior que o numero {}'.format(num2,num1))
        if num1 == num2:
            print('os numeros sao iguais')
    elif opção == 4:
            print('digite outros dois numeros: ')
            num1 = int(input('digite outro valor num1: '))
            num2 = int(input('digite outro valor num2: '))
    if opção == 5:
        print('voce saiu do programa')
print('acabou')
'''

#desafio 60

'''
n = int(input('digite um numero para calcular seu fatorial: '))
c = n 
f = 1
print('calculando{}! = '.format(n), end='')
while c > 0:
    print('{}'.format(c), end='')
    print(' x ' if c > 1 else ' = ', end='')
    f *= c 
    c -= 1
print('{}'.format(f))
'''

'''
primeiro = int(input('digite o primeiro termo: '))
razão = int(input('digite a razão: '))
decimo = primeiro + (10 - 1) * razão
for c in range (primeiro, decimo + razão, razão):
     print('{}'.format(c), end='- ')
print('FIM')
'''

'''
primeiro = int(input('digite o primeiro termo: '))
razão = int(input('digite a razão: '))
decimo = primeiro + 10  * razão
c = 1
while c in range (primeiro, decimo, razão):

     
     print('{}'.format(c), end='- ')
print('FIM')
'''