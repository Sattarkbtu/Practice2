names = ["Alice","Bob"]
ages = [20,25]

for i,name in enumerate(names):
    print(i,name)

for n,a in zip(names,ages):
    print(n,a)
