n = 7
matches = 0
while n > 1:
    matches = matches + n // 2
    n = n - n // 2
print(matches)
