party_goers={'Эндрю','Барбара','Кэрол','Дэвид'}
print('Тип данных party_goers:',type(party_goers))
print('Идет ли Дэвид на вечеринку?','Дэвид'in party_goers)
print('Идет ли Келли на вечеринку?','Келли'in party_goers)
students={'Эндрю','Келли','Линн','Дэвид'}
commons=party_goers.intersection(students)
party_students=list(commons)
print('Студенты на вечеринке:',party_students)
print('Первый студент  на вечеринке:',party_students[0])
