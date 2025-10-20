real_age = 78
name = input('Здравствуйте!Как Вас зовут? ')
print(f'Очень приятно, {name}! Меня зовут Марк')
age = int(input('Сколько вам лет? '))
if age < real_age:
    age_difference = real_age - age
    print(f'Да,{name}, я старше Вас на {age_difference} лет')
else:
    age_difference = age - real_age
    print(f'Да,{name}, Вы старше меня на {age_difference} лет')
programming = input('Вам нравится программировать? ')
if programming == 'да':
    print('Превосходно!Уверен, у Вас получится написать множество полезных и хороших программ.')
else:
    print('Жаль. Я думал, Вы сможете написать интересную программу для меня.')