def show_student(student):
    print(student["name"])
    print(student["age"])

    student={
        "name" : "pooja",
        "age" : 21
    }

    show_student(student)

    def greet():
        print ("hello world")

        greet()


        def greet(name):
            print("hello" , name)
            greet("pooja")
            greet("amit")

    def add(a,b):
        return a+b
    result = add(10, 20)

    print(result)


    def add(a,b):
        return a+b
    result= add(10,20)
    reint(result)
    