c = str(input('Digite o nome de uma cidade: '))
s = c.upper().split()
if ('SANTO' in s[0]) == True:
    print('Tem Santo no nome.')
else:
    print('Não tem Santo no nome.')
