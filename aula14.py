a = 'AAAA'
b = 'BBBB'
c = 1.1

formato = 'b={nome2} a={nome1} a={nome1} c={nome3:.2f}'
print (formato.format(
    nome1=a, nome2=b, nome3=c
))