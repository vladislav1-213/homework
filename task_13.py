# дан список.создать новый,сдвинутый на 1 элемент в лево
list = [1, 2, 3, 4, 5]
list2 = []

if len(list) > 0:
    i = 1

    while i < len(list):
        list2.append(list[i])
        i += 1

    list2.append(list[0])

print(list2)