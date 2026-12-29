

class A:
    def introduce(self):
        print("Hello I am a")

class B(A):
    def introduce(self):
        print("Hello I am b")

print("-----------------------")
print("Objects")
a = A()
a.introduce()
b = B()
b.introduce()

print("-------------------------------")
print("Table")
t = [a, b]
for i in t:
    i.introduce()

