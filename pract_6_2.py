my_dict = {'Polina': 2004, 'Dima': 1945,'Alina': 1990, 'Sveta': 2011}
print('Dict: ', my_dict)
print('Existing value: ', my_dict.get('Alina'))
my_dict.update({'Lena': 2006, 'Misha': 2000})
a = my_dict.pop('Dima')
print('Deleted value: ', a)
print('Modified dictionary:', my_dict)

my_set = {1,1,1,1,5,5,3,4,2,6,2,1,1,'mum', 'mother', 'mum','mommy', False,  (3,6,2,4,4,2,3,3,8)}
print('Set:', my_set)
my_set.add(8)
my_set.add('mim')
my_set.remove(1)
print('Modified set: ', my_set)