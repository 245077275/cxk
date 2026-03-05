# class Car:
#     def __init__(self,color,age):
#         self.age=age
#         self.color=color
#
#     def show(self):
#         print(f"age:{self.age},color={self.color}")
#
#     def __str__(self):
#         return f"color:{self.color},age:{self.age}"
# c1=Car("green",200)
# c1.show()
#
# print(34*"--")
#
#
# print(c1)
#
# print(34*"--")
#
#
# class Car:
#     def __init__(self,size):
#         self.size=size
#
#     def __str__(self):
#         return f"{self.size}"
#     def show(self):
#         print(f"{self}is not deleted")
#     def __del__(self):
#         print(f"{self}is deleted")
#
# c1=Car(3000)
# c1.show()

# Some changes

# class Sport:
#     def __init__(self):
#         self.weight=100
#
#     def run(self):
#         self.weight=self.weight-0.5
#         print(f"if you run,you could decrease 0.5kg,and now is {self.weight}")
#     def eat(self):
#         self.weight=self.weight+2
#         print(f"if you eat,you could increase 2kg,and now is {self.weight}")
#
# junhe=Sport()
# junhe.run()
# junhe.run()
# junhe.run()
# junhe.run()
# junhe.run()
# junhe.eat()
# print(66*"-")

# class Cook:
#     def __init__(self,time):
#         self.time=time
#         self.condiments=[]
#
#     def judge(self):
#         if 0<=self.time<3:
#             print("the tomato is not ripe")
#         elif 3<=self.time<7:
#             print("the tomato is half ripe")
#         elif 7<=self.time<12:
#             print("the tomato is ripe")
#         elif 12<=self.time:
#             print("the tomato is burnt")
#         else:
#             print("please retype!")
#     def add_condiment(self,condiment):
#         self.condiments.append(condiment)
#     def __str__(self):
#         return f"add {self.condiments}to tomato"
# food=Cook(6)
# food.judge()
# food.add_condiment("chili")
# print(food)
# print(34*"-")

# class Father:
#     def __init__(self):
#         self.gender="male"
#
#     def smoke(self):
#         print("smoking is bad for our health")
#
# class Son(Father):
#     pass
#
# junhe=Son()
# junhe.smoke()
# print(f"{junhe.gender}")


class Master:
    def __init__(self):
        self.method="[kungfu]"

    def cook(self):
        print(f"use {self.method} to do bread")

class School:
    def __init__(self):
        self.method="[professional way]"
    def cook(self):
        print(f"use {self.method} to do bread")
class Prentice(Master,School):
    pass
junhe=Prentice()
junhe.cook()