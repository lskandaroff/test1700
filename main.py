# i = 1
#
# while i < 11:
#     print(i)
#     i = i + 1

# name = input('Ismingizni kiriting: ')
#
# i = 1
#
# while i < 6:
#     print(name)
#     i = i + 3



# while True:
#     name = input('ISm kiriting: ')
#     if name == 'ali':
#         break
#
#     else:
#         print('Yana ism kiriting')

# while True:
#     parol = int(input('Parolni kiriting: '))
#
#     if parol == 2552:
#         print('Wi fi ga ulandi')
#         break
#
#     else:
#         print('Parol xato qaytadan urinib koring')


# i = 2
#
# while i <= 50:
#     print(i)
#     i = i + 3

# parol = '1234'
# kiritilgan = ''
#
# while kiritilgan != parol:
#     kiritilgan = input('Parolni kiriting: ')
#
# print('Xush kelibsiz')


# for son in range(11):
#     print(son)
#
# students = ['Ali', 'Vali', 'Sara']
# name = input('Qidirayotgan ismni kiriting: ')
#
# for student in students:
#     if student == name:
#         print('Siz qidirgan ism topildi')
#
#     else:
#         print('Siz qidirgan ism yoq')


# matn = 'Assalomu alaykum'
#
#
# for i in matn:
#
#     if i in 'Aaeoui':
#         print(i)
#
# for i in range(11):
#     print(f'{i} kvadrat: ', i ** 2)

#
# sonlar = [1, 4, 7, 2, 6]
# yigindi = 0
#
# for i in sonlar:
#     yigindi = yigindi + i
#
# print(yigindi)



# for i in range(11):
#     print(i)

# for i in range(5, 11):
#     print(i)

# for i in range(5, 11, 2):
#     print(i)

# for i in range(1, 11, 2):
#     print(i)

# while True:
#     amal = input('Amalni kiriting: +, -, /, *, ** chiqish uchun exit: ')
#
#     if amal == 'exit':
#         print('Xayr')
#         break
#
#     a = float(input('1-sonni kiriting: '))
#     b = float(input('2-sonni kiriting: '))
#
#     if amal == '+':
#         print(f'Yigindi: {a} + {b} = {a + b}')
#
#     elif amal == '-':
#         print(f'Ayirma: {a} - {b} = {a - b}')
#
#     elif amal == '*':
#         print(f'Kopaytma: {a} * {b} = {a * b}')
#
#     elif amal == '/':
#         if b == 0:
#             print('0 ga bolib bolmaydi')
#         else:
#             print(f'Bolinma: {a} / {b} = {a / b}')
#
#     elif amal == '**':
#         print(f'Daraja: {a} darajsi {b}: {a ** b}')
#
#     else:
#         print('Notogri amal kiritdingiz!')

# for i in range(-2, 11, 2):
#     print(i)

# for i in range(1, 11, 2):
#     print(i)


# matn = 'Python'
#
# print(matn[0])
# print(matn[-1])
#
# matn = 'Dasturlash'
#
# print(matn[0:4])
# print(matn[2:8])
# print(matn[:3])
# print(matn[3:])
# print(matn[::2])
# print(matn[::-1])


while True:
    soz = input('Soz kiriting: ')


    if soz !=  soz[::-1]:
        print('Bu oddiy soz', soz[::-1])

    else:
        print('Bu palindrom: ', soz)

    if soz == '0':
        break
















