#Exercício 35

import time
print('-=-'*20)
print('******************Analisador de triângulos******************')
print('-=-'*20)
time.sleep(.5)
r1 = float(input('Digite o comprimento da primeira reta: '))
r2 = float(input('Digite o comprimento da segunda reta: '))
r3 = float(input('Digite o comprimento da terceira reta: '))
l1 = [r1, r2, r3]
l2 = sorted(l1)
time.sleep(.5)
print('PROCESSANDO...')
print('')
time.sleep(2)
if l2[2] < (l2[0]+l2[1]):
    print('Estas retas PODEM FORMAR um triângulo.')
else:
    print('Estas retas NÃO PODEM FORMAR um triângulo')
