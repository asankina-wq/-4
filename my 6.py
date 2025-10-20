score = (input("Введите счет: "))
team_1, team_2 = map(int, score.split(":"))
if team_1 > team_2:
    print("1")
elif team_1 < team_2:
    print("2")
else:
    print("0")