mutable_list = [7,8,5,4,3]
immutable_var = 8, 'cake', True, mutable_list
print('Immutable tuple: ', immutable_var)

#immutable_var[2] = False #не получается, тк элементы кортежа неизменяемы
immutable_var[3][2] = 1 #первый индекс - списка, второй элемента списка
print('Mutable list: ', mutable_list)