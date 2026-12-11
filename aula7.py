'''
n1 = int(input('um valor: '))
n2 = int(input('outro valor: '))
s = n1+n2
m = n1*n2
d = n1/n2
di = n1 // n2
e = n1 ** n2 
print('a soma é {}, o produto é {} e a divisão é {:3f}'.format(s, m, d), end= '>>>')
print('divisão inteira {} e potencia {}'.format(di, e))
'''

#desafio 005
'''
numero = int(input('Digite um numero: '))
antecessor = numero -1 
sucessor = numero +1

print('o antecessor do numero é {} e o sucessor é {}'.format(antecessor, sucessor))
'''

#desafio 006
'''
numero = int(input('digite um numero: '))
num_dobro = numero *2
num_triplo = numero *3
raiz_quad = numero **2

print('o dobro do numero é {}, o triplo é {} e a raiz quadrada é {}'.format(num_dobro, num_triplo, raiz_quad))
'''

#desafio 007
'''
nota1 = int(input('digite a nota de matematica: '))
nota2 = int(input('digite a nota de portugues: '))
media = (nota1 + nota2)/2

print ('a media das notas é {}'.format(media))
'''

#desafio 008

'''
valor = int(input('digite a quantidade em metros: '))
centimetros = valor *100
milimetros = valor *1000

print('o valor em centimetros é {} e o valor em milimetros é {}'.format(centimetros, milimetros))
'''

#desafio 009
'''
numero = int(input('digite um numero: '))

numero1 = 1
numero2 = 2
numero3 = 3 
numero4 = 4
numero5 = 5 
numero6 = 6 
numero7 = 7
numero8 = 8
numero9 = 9
numero10 = 10

num1 = numero*1
num2 = numero *2
num3 = numero *3
num4 = numero *4
num5 = numero *5
num6 = numero *6
num7 = numero *7
num8 = numero *8
num9 = numero *9
num10 = numero *10

print('a tabuada do numero é:')
print('{}x{}={}'. format(numero,numero1, num1) )
print('{}x{}={}'. format(numero,numero2, num2) )
print('{}x{}={}'. format(numero,numero3, num3) )
print('{}x{}={}'. format(numero,numero4, num4) )
print('{}x{}={}'. format(numero,numero5, num5) )
print('{}x{}={}'. format(numero,numero6, num6) )
print('{}x{}={}'. format(numero,numero7, num7) )
print('{}x{}={}'. format(numero,numero8, num8) )
print('{}x{}={}'. format(numero,numero9, num9) )
print('{}x{}={}'. format(numero,numero10, num10) )
'''



#desafio 10

'''
dinheiro = int(input('quanto dinheiro voce tem na carteira em reais: '))

dolares = dinheiro/5.05

input('voce pode comprar {} dolares'.format(dolares))
'''


#desafio 11

'''
altura = int(input('qual a altura da sua parede: '))
largura = int(input('qual a largura da sua parede: '))
area = altura * largura
litros = area/2


print('a area da sua parede é {}, voce consegue pintar a mesma com ' \
'{} litros de tinta'.format(area, litros))
'''

#desafio 12


'''
preco = int(input('diga o preco do produto: '))

preco_desc = 0.95 * preco

print('o valor do produto com desconto é {}'.format(preco_desc))
'''


#desafio 13


salario = int(input('digite seu salario: '))
novo_salario = 1.15 * salario

print('o seu novo salario com aumento é {}'.format(novo_salario))