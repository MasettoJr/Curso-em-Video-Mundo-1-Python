from math import radians, sin, cos, tan
ag = float(input('Digite o ângulo que você deseja: '))
ar = radians(ag)
s = sin(ar)
c = cos(ar)
t = tan(ar)
print('O ângulo de {} tem o SENO de {:.2f}\nO ângulo de {} tem o COSSENO de {:.2f}\nO ângulo de {} tem a TANGENTE de {:.2f}'.format(ag, s, ag, c, ag, t))
