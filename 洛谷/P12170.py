boss = 2025
for i in range(1, 406):
    if boss > 0:
        boss -= 5
        boss -= 2 if i%2 == 0 else 15
        if i%3 == 0:
            boss -= 7
        elif i%3 == 2:
            boss -= 10
        else:
            boss -= 2
    else:
        print(i-1)
        break    