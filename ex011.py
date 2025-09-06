n1 = float(input('Altura da parede em metros? '))
n2 = float(input('Largura da parede em metros? '))
a = n1 * n2
print('A área da parede é de {}m². Para pintar esta parede, serão necessários {:.2f} litros de tinta.'.format(a, a/2 ))
