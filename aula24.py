#Operadores in e not in
#strings sao iteraveis
# 0  1  2  3  4  5 
# o  t  a  v  i  o
#-6 -5 -4 -3 -2 -1
# nome = 'otavio'
#print (nome[2])
#print (nome[-4])
##nome = 'otavio'
#print ('vio' in nome)
#print ('zero' in nome)
#print (10 * '-')
#print ('vio' not in nome)
#print ('zero' not in nome)

nome = input ('Digite seu nome:')
encontrar = input('Digite o que deseja encontrar:')

if encontrar in nome:
    print(f'{encontrar} esta em {nome}')
else:
    print(f'{encontrar} nao esta em {nome}')

