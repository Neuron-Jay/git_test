def hello(name):
    print(f'Hello, {name}')

num = []
total = []
for i in range(1,10):
    num.append(i)
    total.append(sum(num))

print(num)
print(total)