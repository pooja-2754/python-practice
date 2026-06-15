def square(number):
    return number *number 

print(square(5))

def introduce(name , age):
    print("My name is ",name)
    print("I am", age ,"years old")

introduce("Pooja", 21)

fruits= ["Apple", "Mango", "Banana"]

for fruit in fruits:
    print(fruit)

#function def
def marks(eng , math):
    print("my fev subject is math and marks is: ", math)
    print("in english i have marks:" ,eng)
print(marks(90,99)) #function call

def goodday():
    print("hey have a good day")
goodday()


def greetings():
    def greet(day):
    if day == "Monday":
        print("Hey! Today is Monday. Have a good day.")
    elif day == "Tuesday":
        print("Hey! Today is Tuesday. Have a great day.")
    elif day == "Wednesday":
        print("Hey! Today is Wednesday. Keep going!")
    elif day == "Thursday":
        print("Hey! Today is Thursday. Stay productive!")
    elif day == "Friday":
        print("Hey! Today is Friday. Weekend is near!")
    elif day == "Saturday":
        print("Hey! Today is Saturday. Enjoy your day!")
    elif day == "Sunday":
        print("Hey! Today is Sunday. Have a relaxing day!")
    else:
        print("Invalid day!")

greet("Monday")
