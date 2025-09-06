#Exercício 31

print('\033[1;31m-=-\033[m' * 20)
print('                \033[36mCalculadora de passagens\033[m')
print('\033[1;31m-=-\033[m' * 20)
d = int(input('\033[32mQual será a distância da sua viagem em km?\n\033[m'))
if d <= 200:
    print('\033[32mSua passagem irá custar R$ {:.2f}.\033[m'.format(d*0.5))
else:
    print('\033[32mSua passagem irá custar R$ {:.2f}.\033[m'.format(d*0.45))
