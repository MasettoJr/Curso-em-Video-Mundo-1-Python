import math
co = float(input('Comprimento do cateto oposto: '))
ca = float(input('Comprimento do cateto adjacente: '))
h = math.sqrt((pow(co, 2) + pow(ca, 2)))
print('O comprimento da hipotenusa é: {:.2f} cm.'.format(h))
