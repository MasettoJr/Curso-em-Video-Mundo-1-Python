#Exercício 27

n = str(input('\033[32mDigite seu nome completo: \033[m'))
s = n.split()
print('\033[36mOlá,\033[m \033[31m{}\033[m\033[36m. Muito prazer em te conhecer!\033[m'.format(s[0]))
print('\033[36mSeu primeiro nome é {}.\033[m'.format(s[0]))
print('\033[36mSeu último nome é {}.\033[m'.format(s[-1]))
