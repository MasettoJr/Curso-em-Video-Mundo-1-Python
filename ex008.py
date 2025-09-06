v = float(input('Digite um valor.'))
cm = v * 100
mm = v * 1000
km = v / 1000
hm = v / 100
dam = v / 10
dm = v * 10

print('{} metros é igual a:\n{} centímetros\n{} milímetros\n{} quilômetros\n{} hectômetros\n{} decâmetros\n{} decímetros.'.format(v, cm, mm, km, hm, dam, dm))

