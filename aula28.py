

nome= input ('digite seu nome')
idade= input ('digite sua idade')

if nome and idade:
    print (f'seu nome é {nome}')
    print (f'seu nome invertido é {nome[::-1]}')

    if ' ' in nome:
        print ('o seu nome contem espaco')
    else:
        print ('seu nome nao contem espaço')

    print ('seu nome tem', len(nome ), 'letras')
    print ('a primeira letra do seu nome é', nome[0])
    print ('a ultima letra do seu nome é', nome[7:8:1])
else:
    print("desculpe, voce deixou campos vazios")
