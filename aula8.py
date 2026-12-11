'''
import random
num = random.randint(1,10)
print(num)
'''

#desafio 16

'''
numero = float(input('Digite um numero real qualquer: '))

import math
numero = math.trunc(numero)
print(numero)
'''

#desafio 17

'''
import math 

num1 = float(input('digite o cateto oposto: '))
num2 = float(input('digite o cateto adjascente: '))

hipotenusa = math.hypot(num1, num2)

print ('o valor da hipotenusa é {:2f}'.format(hipotenusa))
'''


#desafio 18
'''
import math

angulo = float(input('digite um angulo qualquer: '))


angulo_rad = math.radians(angulo)

se = math.sin(angulo_rad)
co = math.cos(angulo_rad)
tan = math.tan(angulo_rad)

print('O seno do angulo é {}, o cosseno é {} e a tangente é {}'.format(se, co, tan))
'''

#desafio 19

'''
import random

nome1 = (input('digite o nome do primeiro aluno: '))
nome2 = (input('digite o nome do segundo aluno: '))
nome3 = (input('digite o nome do terceiro aluno: '))
nome4 = (input('digite o nome do quarto aluno: '))

lista = [nome1, nome2, nome3, nome4]

sorteado = random.choice(lista)


print('o sorteado foi: {}'. format(sorteado))
'''

#desafio 20
'''
import random

nome1 = (input('digite o nome do primeiro aluno: '))
nome2 = (input('digite o nome do segundo aluno: '))
nome3 = (input('digite o nome do terceiro aluno: '))
nome4 = (input('digite o nome do quarto aluno: '))

lista = [nome1, nome2, nome3, nome4]

random.shuffle(lista)


print('a ordem do sorteio foi: {}'. format(lista))
'''

#desafio 21

import pygame 
pygame.init()
pygame.mixer.music.load('ex021.mp3')
pygame.myxer.music.play()
pygame.event.wait()
