
marks=int(input("enter the marks"))
attendence=int(input("enter the attendence"))
age=int(input("enter the age"))
special_pass=(input("do you have special_pass"))
if marks >=90:
     print("A")
elif marks >=75:
         print("B")
elif marks >=40:
             print("pass")
else:
             print("fail")
if age >=18:
            if(marks >=80 and attendence >=75)or special_pass== "yes":
                            print("scholarship allowed")
            else:
                  print("scholarship denied")
else:
        print("age not eligible for scholarship")

