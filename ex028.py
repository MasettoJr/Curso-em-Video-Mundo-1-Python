#Exercício 28

import random
import time
list = [0, 1, 2, 3, 4, 5]
c = random.choice(list)
p = int(input('\033[34mVou pensar em um número entre 0 e 5. Tente adivinhar...\033[m\n\033[36mEm que número eu pensei?\033[m\n'))
print('\033[33mPROCESSANDO A RESPOSTA...\033[m')
time.sleep(.3)
print('|**********', end = '')
time.sleep(1)
print('*************************', end = '')
time.sleep(.3)
print('**********', end = '')
time.sleep(1)
print('**********', end = '')
time.sleep(.7)
print('*******************************', end = '')
time.sleep(.7)
print('******************', end = '')
time.sleep(.7)
print('*****************************', end = '')
print('**********|')
time.sleep(1)
if p == c:
    print('\033[32mPARABÉNS\nVocê conseguiu me vencer!\033[m')
else:
    print('\033[31mGANHEI!\nEu pensei no número {} e não no {}!\033[m'.format(c, p))
