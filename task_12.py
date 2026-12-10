#дан список :{....}
#добавить каждому ключу число ранное длине этого ключа

per = {'test': 'test_value', 'europe': 'eur', 'dollar': 'usd', 'ruble': 'rub'}

keys = list(per.keys())
i = 0

while i < len(keys):
    per2 = keys[i]
    per[per2] = len(per2)
    i += 1

print(per)