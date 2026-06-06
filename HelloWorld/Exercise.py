# display even number (1-10)
# 2 4 6 8 even number
count = 0
for num in range(1, 10):
    if num % 2 == 0:
        count += 1
        print(num)
print(f"we have {count} even numbers")
