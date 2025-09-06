# Exercício 26

f = str(input('\033[31mDigite uma frase: '))
r = f.upper().replace('Á', 'A').replace('À', 'A').replace('Ã', 'A').replace('Ä', 'A').replace('Â', 'A').replace('Å', 'A')
print('A letra A aparece {} vezes na frase.'.format(r.strip().count('A')))
print('A primeira letra A apareceu na posição {}.'.format(r.strip().find('A')+1))
print('A última letra A apareceu na posição {}.'.format(r.strip().rfind('A')+1))
