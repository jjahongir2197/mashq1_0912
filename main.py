list comprehension

1 - misol

result = [x ** 2 for x in range(1, 11)]
print(result)

2 - misol

result = [x for x in range(1, 21) if x % 2 == 0]
print(result)

3 - misol

result = [x for x in range(1, 31) if x % 2 == 1]
print(result)

4 - misol

words = ["apple", "banana", "pear"]
result = [len(w) for w in words]
print(result)

5 - misol

words = "So'z"
result = [char for char in words]
print(result)

6 - misol

result = [x ** 3 for x in range(1, 6)]
print(result)
