#file = open(r"C:\Users\Dom_0\Desktop\TEST.txt", mode="r+", encoding="utf-8")
#print(file.readlines())
import random

def generate():
    with open("./million.txt", mode="w+", encoding="utf-8") as file_2:
        million = []
        for i in range(1_000_001):
            r = random.randint(0, 100)
            million.append(str(r))
        file_2.write(",".join(million))

#generate()

def sumrise():
    print("s")
    with open("./million.txt", mode="r", encoding="utf-8") as file:
        content = file.read()
        print(content[0:100])
        mas = content.split(',')
        print(mas[0:100])
        sumn = 0
        for n in mas:
            sumn = sumn + int(n)
        print(sumn)

sumrise()