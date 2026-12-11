'''
desafio1
n1 = int(input('digite um numero: '))
n2 = int(input('digite mais um numero: '))
s = n1 + n25

print ('a soma entre {} e {} vale {}'.format(n1,n2,s))
'''

#desafio2
numero = input('digite um numero: ')
tipo_do_numero = type(numero)
letra_maiuscula = numero.isupper()
letra_numero = numero.isalnum()

print('o tipo do numero é {}'.format(tipo_do_numero))
print('o numero so tem letra maiuscula:  {}'.format(letra_maiuscula))
print('o numero so tem letra e numero:  {}'.format(letra_numero))