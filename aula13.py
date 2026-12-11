'''
s = 0
for c in range(0, 4):
    n = int(input('digite um valor: '))
    s += n 
print('o somatorio de todos os valores foi {}'.format(s))
'''

#desafio 46

'''
import time
for c in range(10, 0, -1):
    print('EM {}'.format(c))
    time.sleep(1)
print('BOOOM!')
'''


#desafio 47

'''
for c in range (0, 51, 2):
    print(c)
print('FIM')
'''

#desafio 48

'''
soma = 0
cont = 0
for numero in range (1, 501, 2):
    if numero % 3 == 0:
        soma = soma + numero 
        cont = cont + 1
print('a soma de todos os {} numeros impares que sao multiplos de 3 é: {}'.format(cont, soma))
'''


#desafio 49

'''
num = int(input('Digite um numero para ver sua tabuada: '))
for c in range(1,11):
    print('{} x {:2} = {}'.format(num, c, num*c))
'''

#desafio 50


'''
s = 0
for c in range (1, 7):
     numeros = int(input('digite um numero: '))    
     if numeros % 2 == 0:
        s = s + numeros     
else:
        print('a soma dos numeros pares é de: {}'.format(s))

'''


# desafio 51

'''
primeiro = int(input('digite o primeiro termo: '))
razão = int(input('digite a razão: '))
decimo = primeiro + (10 - 1) * razão
for c in range (primeiro, decimo + razão, razão):
     print('{}'.format(c), end='- ')
print('FIM')
'''


#desafio 52

'''
numero = int(input('digite um numero inteiro: '))
tot = 0
for c in range (1, numero + 1):
    if numero % c == 0:
        print('\033[33m', end='')
        tot = tot + 1
    else:
        print('\033[31m', end='')
    print('{} '.format(c), end='')

print('\n\033[mO numero {} foi divisivel {} vezes'.format(numero, tot))
if tot == 2:
    print(' E por isso ele é PRIMO!')
else:
    print(' E por isso ele NÃO É PRIMO!')
'''

#desafio  53

'''
frase = input('digite uma frase: ').strip().upper()
palavras = frase.split()
junto = ''.join(palavras)
inverso = ''
for letra in range(len(junto) - 1, -1, -1):
    inverso += junto[letra]
print('o inverso de {} é {}'. format(junto, inverso))
if inverso == junto:
    print('temos um palindromo!')
else:
    print(' a frase digitada nao é um palindromo!')

'''

#desafio 54

'''
from datetime import date
ano_atual = date.today().year
maior_idade = 0
menor_idade = 0

for c in range(1, 8):
    ano_nascimento = int(input('Pessoa {} digite seu ano de nascimento: '.format(c)))
    idade = ano_atual - ano_nascimento
    if idade > 18:
            maior_idade += 1
    else:
            if idade < 18:
                menor_idade += 1
print('temos {} pessoas maiores de idade e {} pessoas menores de idade'.format(maior_idade, menor_idade))

'''

# desafio 55

'''
maior = 0
menor = 0
for c in range (1, 6):
    peso = int(input('peso da {} pessoa: '.format(c)))
    if c == 1:
        maior = peso
        menor = peso
    else:
        if peso > maior:
            maior = peso
        if peso < menor:
            menor = peso
print(' o maior peso lido foi de {}kg'.format(maior))
print(' o menor peso lido foi de {}kg'.format(menor))
'''

# desafio 56

'''
somaidade = 0
mediaidade = 0
maioridadehomem = 0
nomevelho = 0
totmulher20 = 0 

for c in range(1, 5):
    print('----- {}ª PESSOA -----'.format(c))
    nome = str(input('nome: ')).strip()
    idade = int(input('idade: '))
    sexo = str(input('sexo [M/F]: ')).strip()
    somaidade += idade
    if c == 1 and sexo in 'Mm':
        maioridadehomem = idade
        nomevelho = nome
    if sexo in 'Ff' and idade < 20:
        totmulher20 += 1
mediaidade = somaidade / 4
print('a media de idade do grupo é de {} anos'.format(mediaidade))
print('o homem mais velho tem {} anos e se chama {}'.format(maioridadehomem, nomevelho))
print('ao todo sao {} mulheres com menos de 20 anos'.format(totmulher20))
'''