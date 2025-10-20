result_1, result_2, result_3 = map(int, input("Введите ваши рекорды: ").split())
if result_1 > result_2 and result_1 > result_3:
    print(result_1)
elif result_2 > result_1 and result_2 > result_3:
    print(result_2)
else:
    print(result_3)