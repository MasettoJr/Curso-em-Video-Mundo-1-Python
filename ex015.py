d = int(input('Quantos dias alugados? '))
km = int(input('Quantos Km rodados? '))
v = (d * 60) + (0.15 * km)
print('O total a pagar é de R$ {:.2f}.'.format(v))
