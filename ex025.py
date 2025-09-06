#Exercício 25

n = str(input('\033[31mQual é o seu nome completo?'))
print('\033[4;33;44mSeu nome tem Silva?\033[m\n\033[4;33;44m{}\033[m'.format('SILVA' in n.upper().strip()))
