info={'name':'Bob','ref':'Python','sys':'Win'}
print('info:',type(info))
print('Словарь:',info)
print('\nСправочник:',info['ref'])
print('\nКлючи:',info.keys())
del info['name']
info['user']='Tom'
print('\nСловарь:',info)
print('\nЕсть ли здесь ключ name?:','name'in info)
