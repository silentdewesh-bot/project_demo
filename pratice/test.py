import hashlib,os

text = "hello"
salt = os.urandom(16)

hash_value = hashlib.sha256(salt + text.encode()).hexdigest()

print(hash_value)



'''#finding the word in or text
def find_word():
    data = True
    word = "pythoddn"
    No_line = 1
    with open("pratice.txt" , "r")as f:
        while data:
            data = f.readline()
            if (word in data):
                    print(No_line)
                    return 
            No_line +=1
        
        
    return -1
print(find_word()) 



#WAF to count the number of lines present in a text file.
def nount_num ():
    count =0
    with open("pratice.txt" ,"r")as f:
        
        return len(f.readlines())
     
              
print(nount_num())

#WAF to check whether a given word exists in a file or not.
 #Print True or Fals
def  count_exist():
   
    with open("pratice.txt" , "r")as f:
         count= 0
         data= f.read()
         word = "python"
         if word in data:
            print(True)
         else:
            print(False)
           
    
text = count_exist()  
  
#WAF to read a file and print all lines in reverse order.
def rev_text():
    with open ("pratice.txt" , "r")as f:
        data = f.readlines()
        for line in reversed(data):
            return(line.strip())
        
print(rev_text()) 


#WAF to count the number of uppercase and lowercase characters in a file.
def cpunt_upp_low():
    upper = 0
    lower=0
    with open("pratice.txt" ,"r")as f:
        data = f.read()
    for char in data:
        if char.isupper():
            upper +=1
        elif char.islower():
            lower+=1
    print("uppercasr letter :" , upper)
    print("lowercase letter :" , lower)      
cpunt_upp_low()  



#From a file containing numbers separated by spaces, print the sum of all numbers.
def sumof_num ():
    sum =0
    with open("pratice.txt" ,"r")as f:
        data=f.read()
        print(data)
        number = data.split()
    for num in number:
        sum += int(num)
    print("The sum of ",data ,":" , sum)
sumof_num()


#WAF to count the number of even and odd numbers from a file containing comma-separated numbers.
def count_odd_even():
    count_even= 0
    countt_odd=0
    with open("pratice.txt","r")as f:
        data= f.read()
        text = data.split(",")
        for char in text:
            n = int(char)
            if n %2 ==0:
                count_even+= 1
            else:
                countt_odd += 1
    result ={
            "Total number of even are" :count_even,
            "Total number of odd are" :countt_odd,
        } 
    return result
print(count_odd_even())           




#WAF to remove all blank lines from a file.
def remove_blankspace():
    with open("pratice.txt", "r")as f:
        data = f.readlines()

    with open("pratice.txt", "w")as f:
        for line in data:
            if line.strip() != "":
                f.write(line)
            
remove_blankspace()        
    

#WAF to read a file and create another file containing only palindromic words.
def pallindrome_words():
    with open("pratice.txt" ,"r")as f1:
        data=f1.read()
        words= data.split()
    with open("palindrome.txt" ,"w")as f2:
        for ele in words:
            if ele == ele[::-1]:
                f2.write(ele +"\n")          
pallindrome_words(




#WAF to read a file and create a dictionary where
#key → word
#value → frequency of that word
def frequest_words():
    freq= {}
    with open ("pratice.txt", "r")as f:
        text=f.read().upper()
    word = text.split()
    for words in word:
        if words in freq:
                freq[words]+=1
        else:
                freq[words]=1
    return freq
result = frequest_words()
print (result)    




#WAF to find the most frequently occurring word in a file.
def most_frequently_word ():
    frequent_word={}
    with open("pratice.txt", "r")as  f:
        data= f.read().lower()
        text= data.split()
    for words in  text:
        if words in frequent_word:
            frequent_word[words]+=1 
        else:
            frequent_word[words]=1
    most_word= max(frequent_word , key=frequent_word.get)
    return most_word, frequent_word[most_word]          
result = most_frequently_word()
print("Most frequent word and its count:",result)



#WAF to print all words that appear more than once, without repetition.
def repeate_words() :
    with open ("pratice.txt", "r")as f:
        freq= {}
        data=f.read().lower()
        text= data.split()
        for word in text:
            if word in freq :
                freq[word]+=1
            else:
                freq[word]=1
        print ("words appearing more then once:")
        for word, count in freq.items():
             if count > 1:
               print(word)         

print(repeate_words())



#WAF to read a file and check whether the file content is a valid palindrome (ignore spaces and newlines).
def palindrome():
    with open("pratice.txt", "r")as f:
        data= f.read()
        clean_text= data.replace(" " ,"").replace("\n","")
        if clean_text == clean_text[::-1]:
            return True
        else:
            return False
if palindrome():
    print("File. content is a palindrome")
else:
    print("File content is not a palindeome")
    
        


    
#program of transaction how it is work
class Accounts():
    def __init__(self, bal, acc):
        self.balance=bal
        self.account=acc
        ########## For Debit #############

    def debit(self ,amount):
        self.balance-=amount
        print("Rs :", amount ,"was debited from acccount" ,self.account)
        print("Total amount :" ,self.balance)
        ########## For cridit #############
    def credit(self ,amount):
        self.balance+=amount
        print("Rs :" ,amount ,"is creadited in account ", self.account)
        print("Total amount :" ,self.balance)

        ########## For total amount #############
        
    def get_total(self):
        self.balance()    
acc1=Accounts(10000, 4030100107746010)
acc1.debit(500)



#Create a Car class with attributes: brand, model, price.
#Create methods to display car details and update price.
class Car ():
    def __init__(self,brnad,model,price):
        self.brand=brnad
        self.model=model
        self.price = price
    def car_details(self):
        print("Brand:" ,self.brand)
        print("Model :" ,self.model)  
        print("Price:", self.price)


    def update_price(self ,New_price):
        self.price= New_price  
        print("update price sucessfully")   

car1=Car("Tata",2020,"5000")  
car1.car_details()
car1.update_price(90000)
print("\nAfter the updating the price")
car1.car_details()
 


#Create a BankAccount class with attributes: account_holder, balance.
 #Create methods to deposit, withdraw, and display balance.

class BankAccount():
    def __init__(self,account_holder, balance ,account_n0):
        self.holder=account_holder
        self.balance=balance
        self.acc=account_n0
    def deposite(self,amount):
        self.balance+=amount
        print("Rs:", amount ,"is added in this  account" , self.acc)
        print("Rs:", self.balance, "is total balance in your account")
    def withdraw(self , amount):
        self.balance-=amount
        print("Rs :" , amount,"is withdraw from this account ",self.acc ) 
        print("Rs:", self.balance, "is total balance in your account")   
    def totam_balance(self):
        self.balance()  
acc1 = BankAccount("dewesh " , 500, 4030100104677010)
acc1.deposite(10000)
acc1.withdraw(5000)
acc1.deposite(500)   


#Create a Student class with attributes: name, roll_no, marks of 5 subjects.
 #Create methods to calculate total marks, percentage, and grade    
class Stuudent():
    def __init__(self, name , rool_no, marks):
        self.name= name
        self.roll=rool_no
        self.marks=marks
    def get_avreage(self):
        sum = 0
        for val in self.marks:
            sum += val
        print("The average is:" ,sum/5)    
s1=Stuudent("Dewesh" ,8,[98,60,97,79,89])
s1.get_avreage()



   
#Create a Rectangle class with attributes: length, breadth.
 #Create methods to calculate area and perimeter.
class Rectangular:
    def __init__(self , breath , length):
        self.length = length
        self.breath=breath
    def cal_area(self):
        area= self.length * self.length
        print("The are  of Rectangule is :" ,area)
    def perim(self):
        perimeter= 2*( self.length + self.breath)
        print("The perimerte of Rectangular is :", perimeter)
rec1 = Rectangular(3, 5)
rec1.perim()
rec1.cal_area() 



#Create an Employee class with attributes: name, salary, designation.
 #Create methods to increase salary by given percentage and display employee info.
class Employee():
    def __init__(self , name, salary, desiganation):
        self.name = name
        self.salary= salary
        self.post=desiganation
    def salary_increase(self, percentage):
        self.salary+=self.salary *(percentage/100)
        print(f"salary of {self.name} is increase by{percentage}%")
    def enm_info(self):
        print("Employee name:" ,self.name)
        print("Employee post :" ,self.post)
        print("Employee salary:" , self.salary)
emp1=Employee("Dewesh B.T" , 5000 , "Helper")
emp1.enm_info()
emp1.salary_increase(10)
emp1.enm_info()          



#Create a Book class with attributes: title, author, price.
 #Create methods to apply discount and display book details.
class Book():
    def __init__(self , title, auther, price):
        self.title= title
        self.auther=auther
        self.price=price
    def discount(self, percentage):
        self.price-= (self.price * percentage) / 100
        print(f"you got discount on:{self.title} ")
        print(f" price of Book after {percentage}%  discount $:" ,self.price)
    def books_details(self):
        print("\n Books details ")
        print("Title : " ,self.title)
        print("Auther:" , self.auther)
        print("price $:" , self.price)
     

book1 = Book("Rich dad poor dad" ,"Robert T kiyosaki" ,1000)
book1.discount(10)   
book1.books_details()          




#Create a Result class that takes name and marks of 4 subjects.
 #Create methods to calculate average and result (Pass/Fail).
class Result():
    def __init__(self,name ,marks):
        self.name=name
        self.marks=marks
    def calculate_result(self):
        average = sum(self.marks) / len(self.marks)
        print(f"student name{self.name}")
        print(f"Average{average}")

        if    average >=50:
            print("Result : pass")
        else:
            print("Result : fail. \t TRY AGAIN")
res=Result("Dewesh B.T",[98,78,56,90])
res.calculate_result() 





#Create a ShoppingCart class with attributes: items, total_price.
#Create methods to add item, remove item, and display bill.

class shoppingCard():
    def __init__(self, ):
        self.items=[]
        self.total=0

    def add_items(self, item_name , price):
        self.items.append(item_name)
        self.total +=price
        print(f"{item_name} is add to credit")
    def remove_item(self, item_name, price):
        if self.items in self.items:
            self.items.remove(self.item)   
            self.total-=price
            print(f"{item_name} remove from the cart")
        else:
            print("item does not found")
    def display_bill(self):
        print("\n Shopping bill")
        print("Items :" , self.items)
        print("Total price:" ,self.total )
shopp= shoppingCard()
shopp.add_items( "Apple" , 350)
shopp.add_items("Pen_drive" , 1000)
shopp.add_items( "Avagado" , 550)
shopp.display_bill()




'''


#lectues 09

'''
 area of circle and perimeter of area 
 
class Circle:
    def __init__(self ,radius):
        self.radius=radius

    def area(self):
        return (22/7) * self.radius **2
    
    def perimeter(self):
        return 2 * (22/7) * self.radius
    
c1= Circle(21)
print(c1.area())
print(c1.perimeter())



    
                 ##########pratice########


#Create a BankAccount class with balance attribute and methods to deposit() and withdraw().
#Prevent withdrawal if funds are insufficient.
class BankAccount:
    def __init__(self,balance):
        self.balnce=balance

    def deposite(self,amount):
        self.balnce += amount
        print(f"{amount} is added in your account")
        print(f"The total amount in your account is :{self.balnce } ")

    def withdrawal(self, amount):
        if self.balnce < amount:
            print("Insuffeince Amount \n PLEASE TRY AGAIN")
        else:
            self.balnce -= amount
            print(f"{amount} is withdraw from  your account")
            print(f"Total money in your account is :{self.balnce}")

    def Total_amont(self):
        self.balnce()
Bank=BankAccount(5000)
Bank.deposite(5000)
Bank.withdrawal(15000) 


#Create a class Rectangle with methods to calculate area and perimeter.
#Instantiate objects and display results.

class Rectangular:
    def __init__(self, length, breath):
        self.length= length
        self.breath=breath

    def area(self):
        return self.length * self.breath
    
    def perimeter(self):
        return 2 * (self.length + self.breath)
    
Rect1= Rectangular(2 , 3)
print(f"The area of Rectangular is :{ Rect1.area()}")
print(f"The perimeter of Rectangular is : {Rect1.perimeter()}")


#Create a class Employee and subclass Manager.
#Add a method in Manager to display a manager’s department.
class Employee :
    def __init__(self, name , salary):
        self.name=name
        self.salary=salary

    def show_detaills(self):
        print(f"Name : {self.name}")
        print(f"Salary : {self.salary}")

class Manager(Employee):
    def __init__(self,name, salary, department):
        super().__init__(name, salary)
        self.department=department

    def show_department(self):
        print(f"Department : {self.department}")

emp1=Manager("Dewesh B.T" , 5000 ,"IT")
emp1.show_detaills()
emp1.show_department()


#Create a class Product with attributes name, price, and quantity.
#Add method to calculate total value of products in stock.

class Product:
    def __init__(self, name, price, quantity):
        self.Name=name
        self.Price=price
        self.Quantity=quantity

    def show_details(self):
        print(f"Name: {self.Name}")
        print(f"Price: ${self.Price}")
        print(f"Quantity: {self.Quantity}")
    def calculare(self):
        total= self.Price * self.Quantity
        print(f"Total price of your product is : ${total}")

pro=Product("Apple " , 200 , 4)
pro.show_details()
pro.calculare()


#Create a class Book. Add a class variable to count how many Book objects have been created.

class Book:
    count =0
    def __init__(self,title, auther):
        self.title=title
        self.auther=auther
        Book.count+=1
    def display(self):
        print(f"The titel of Book is:{self.title}")
        print(f"Auhter of Book is : {self.auther}")

b1=Book("Richa dad poor dad" , "Robert .T Kiosaki")
b2=Book("Psycho of Human" , "No auther found")
b2=Book("Atomic Habit" , "heh")
print("Total Book objects created:", Book.count)

#Create a class Car with make, model, and year.
# Write a class method to change the default warranty period.
 
class Car:
    warranty="5 years"
    def __init__(self, make, model,year):
        self.make=make
        self.model=model
        self.year=year

    def show_detail(self):
        print(f"Maker: {self.make}")
        print(f"Model : {self.model}")
        print(f"Year :{self.year}")
        print(f"New warranty :{Car.warranty}")

    @classmethod
    def new_warranty(cls , new_warranty):
        cls.warranty=new_warranty

c1=Car("Red Bull" ,"HGF66U" ,"2010")
c1.show_detail()
print("\n..... changing warranty.... \n")
Car.new_warranty("10 Years")
c1.show_detail()


#Create a class Student that overrides the __str__() special method to return a formatted string.
class Student:
    def __init__(self, name, age , group):
        self.name=name
        self.age=age
        self.group=group

    def __str__(self):
        return f"Student Name: {self.name} , Age= {self.age} , Group:{self.group} "
    
s1=Student("Dewesh" , 19, "C")
print(s1)


#Implement a Shape abstract base class with abstract methods area() and perimeter().
# Create Square, Triangle, and Circle classes inheriting from it.

from abc import ABC , abstractmethod
import math

#Abrast base class
class Shape(ABC):
    @abstractmethod
    def area(self):
        pass
    @abstractmethod
    def perimeter(self):
        pass

    #Square class
class Square(Shape):
    def __init__(self, side):
        self.side=side
    def area(self):
        return self.side * self.side
    def perimeter(self):
        return 4 * self.side
    
#class circle
class Circle(Shape):
    def __init__(self , radius):
        self.radius = radius

    def area(self):
        return math.pi * self.radius **2
    def perimeter(self):
        return 2 * math.pi * self.radius
    
#Tringle class
class Tringle(Shape):
    def __init__(self,a,b,c,height):
        self.a = a
        self.b = b
        self.c = c
        self.height = height
    def area(self):
        return 1/2 * self.b * self.height
    def perimeter(self):
        return self.a + self.b + self.c
s= Square(2)
print("\n The are of square is:" , s.area() )
print("The perimeter of square is :", s.perimeter())

c= Circle(5)
print("\n The are of square is:" , c.area() )
print("The perimeter of square is :", c.perimeter())

t = Tringle (2,4,5,6)
print("\n The are of square is:" , t.area() )
print("The perimeter of square is :", t.perimeter())


#Write a program with a User class.
# Add a method to validate an email (throw an exception if invalid).Use try-except logic.
class User:
    def __init__(self, name,email):
        self.name=name
        self.email=email
    
    def validate_email(self):
        if "@" not in self.email or "." not in self.email:
            raise ValueError(f"{self.email}:Invalid Email Address! ")
        else:
            print(f"{self.email}:Valid email")

users =[
    User("budthapa" ,"budthapa@gmail.com"),
    User("summer" ,"summer@gmialcom"),
    User("hello" ,"hellogmail.com")
]
for u in users:
    try:
        u.validate_email()
    except ValueError as e:
        print("ERROR:" , e)
#Write a program with a User class.
# Add a method to validate an email (throw an exception if invalid).Use try-except logic.
class User:
    def __init__(self, name,email):
        self.name=name
        self.email=email
    
    def validate_email(self):
        if "@" not in self.email or "." not in self.email:
            raise ValueError(f"{self.email}:Invalid Email Address! ")
        else:
            print(f"{self.email}:Valid email")

users =[
    User("budthapa" ,"budthapa@gmail.com"),
    User("summer" ,"summer@gmialcom"),
    User("hello" ,"hellogmail.com")
]
for u in users:
    try:
        u.validate_email()
    except ValueError as e:
        print("ERROR:" , e)



#Create a class Account with static method validate_pin().
#Use it within a subclass SecureAccount to verify transactions.
class Account:
    def __init__(self,owner,balacne , pin ):
        self.owner=owner
        self.balance=balacne
        self.pin=pin

    @staticmethod
    def validate_pin(pin):
        """static= no self/cls needed. just pure logic."""
        if len(str(pin))== 4 and str(pin).isdigit():
            return True
        
        return False
    def check_pin(self,entered_pin):
        return str(entered_pin) == str(self.pin)
    
class Secure_account(Account):
    def trensfer(self,amount,entered_pin):
        if not Secure_account.validate_pin(entered_pin):
            print("Invalid PIN. must be 4 digits")
        
        if not self.check_pin(entered_pin):
            print("Wrong PIN")
        
        if amount > self.balance:
            print("Insuffince balance")
        
        self.balance -= amount
        print(f"Transfer of ${amount} approved. New balance ${self.balance}")
acc=Secure_account(owner="Dewesh",balacne= 5000 ,pin=2007)
# acc.trensfer(1000 , 2007)
acc.trensfer(60 , 2004)
acc.trensfer(4000 , 2007)
acc.trensfer(6 , 200) 




#Create a School class with nested classes for Classroom and Teacher.
# Use composition to show relationships.
class School:
    class Teacher:
        def __init__(self,name, subject):
            self.name=name
            self.subject=subject
        
        def introduction(self):
            print(f" 👩‍🏫Teacher:{self.name} | subject: {self.subject}")

    class Classsroom:
        def __init__(self,room_num , subject ):
            self.Room_num=room_num
            self.subject=subject
            self.student=[]
        def add_studen(self, student_name):
            self.student.append(student_name)
        
        def show_info(self):
            print(f"\n🏫Room:{self.Room_num}")
            self.Teacher.introduction()
            print(f"student:{' , ' .join(self.student) if self.student else 'None'}")
        def __init__(self,school_name,classroom):
            self.school_name=school_name
            self.calssroom=[]
        def add_classroom(self, room_num, teacher_name, subject):
            Teacher=School.Teacher(teacher_name, subject)
            classroom=School.Classsroom(room_num, Teacher)
            self.calssroom.append(self.calssroom)
            return self.calssroom
        def show_school(self):
            print(f"\n🏛️ {self.school_name}")
            print("=" * 25)
            for room in self.calssroom:
                room.show_info()


school=School("Bright Future school")
room_a=school.add_classroom("101" ,"mr dewesh", "c#")
room_b=school.add_classroom("102" ,"mr BT", "python")

room_a.add_student("Alice")
room_a.add_student("Bob")

room_b.add_student("Carlos")
room_b.add_student("Diana")
room_b.add_student("Eva")

school.show_school()






'''

######## CODE WITH HARRY ########
#write a python progeam using function to convert celsius to feheranite
def f_to_c(f):
    return 5 * (f - 32) / 9
f = int(input("Enter the F:"))
c = f_to_c(f)
print(f"{round(c, 2)} ˚C")  


#write recursive function to calcualte the sum of firs n natural numbers.
def sum(num):
    if num == 1:
        return 1
    return sum (num - 1) + num
number = int(input("Enter the number:"))
print(sum(number))



# Write  python function to remove a given word from the list and stripe at the same time
def removes(l , words):
    n = []
    for items in l:
        if not( items == words):
            n.append(items.strip(words))
    return n
names= [ "Dewesh" , "umesh" ,"esh", "summitra" , "keshav"]
print(removes(names,"esh"))
# write a python function to print multificction of the given table
def mulification(num):
    for i in range(1 , 11):
        print(num ,"*", i ,":", num * i)
number = int(input("Enter the number :"))
mulification(number)

"""
1  for snake
-1 for water
0  for gun
"""
import random

computer = random.choice([1, -1, 0])
you = input("Enter the choice (s for snake, w for water, g for gun): ")

youdictonary = {"s": 1, "w": -1, "g": 0}
revdictonary = {1: "snake", -1: "water", 0: "gun"}

younum = youdictonary[you]   # ✅ fixed typo: youum -> younum

print(f"You chose    : {revdictonary[younum]}")    # ✅ younum not you
print(f"Computer chose: {revdictonary[computer]}")

if computer == younum:       # ✅ comparing int vs int
    print("It's a Draw!")
else:
    if computer == -1 and younum == 1:
        print("You win!   🐍 Snake drinks Water")
    elif computer == -1 and younum == 0:
        print("You lose!  💧 Water blocks Gun")
    elif computer == 1 and younum == -1:
        print("You lose!  🐍 Snake drinks Water")
    elif computer == 1 and younum == 0:
        print("You win!   🔫 Gun kills Snake")
    elif computer == 0 and younum == 1:
        print("You lose!  🔫 Gun kills Snake")
    else:
        print("You win!   💧 Water blocks Gun")

#generating the  the table up to n number
def generatetable(n):
    table= ""
    for i in range( 1 , 11):
        table += f" {n} * {i} : {n * i}\n"
    
    with open (f"table{n}.txt", "w")as f:
        f.write(table)

num = int(input("enter the number:"))
for i in range(1, num+1):
    generatetable(i)


    ########## SIMPLE GAME TO GUSS THE NUMBER ##########
import random
n= random.randint(1, 100)
a = -1
gusses = 0
while(a != n ):
    
    a = int(input("Gess the number:"))
    if a > n:
        print("lower number please")
        gusses += 1
    elif(a<n):
        print("Higher number please")
        gusses += 1
print(f"you have the gusses the {n} in attempt:{gusses}")





# from turtle import *
# import colorsys

# # Screen setup
# bgcolor("black")
# speed(0)
# hideturtle()
# colormode(1.0)
# pensize(2)

# h = 0.0  # hue

# for i in range(60):          # number of petals
#     for j in range(18):      # layers inside each petal
#         r, g, b = colorsys.hsv_to_rgb(h, 1, 1)
#         color(r, g, b)

#         h += 0.003

#         circle(180 - j * 6, 90)
#         left(90)
#         circle(180 - j * 6, 90)
#         left(180)

#     left(6)  # rotation between petals

# done()
  

# from turtle import *
# import colorsys
# import math

# # Screen setup
# bgcolor("black")
# speed(0)
# hideturtle()
# colormode(1.0)
# pensize(1.5)

# h = 0.0
# radius = 80     # controls the hole size

# for i in range(120):  # number of leaves
#     r, g, b = colorsys.hsv_to_rgb(h, 1, 1)
#     color(r, g, b)

#     h += 0.006

#     # move outward to create center hole
#     penup()
#     forward(radius)
#     pendown()

#     # draw leaf shape
#     for _ in range(2):
#         circle(180, 60)
#         left(120)

#     penup()
#     backward(radius)
#     pendown()

#     left(7)          # spiral rotation
#     radius += 0.6    # slowly expand outward

# done()


'''

########################. mega_project  ################################
import webbrowser
import pyttsx3
import speech_recognition as sr
import musiclibary
from openai import OpenAI

recongnize = sr.Recognizer()
engin = pyttsx3.init()
newsapi = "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"

def speak(text):
    engin.say(text)
    engin.runAndWait()

def aiprocess(command):
    client = OpenAI(
        base_url="https://integrate.api.nvidia.com/v1",
        api_key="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",
    )
    completion = client.chat.completions.create(
        model="meta/llama-3.1-8b-instruct",
        messages=[
            {
                "role": "system",
                "content": "You are a virtual assistence name jarvis, skilled in genaral task lile Alexa, siri and google."
            },
            {
                "role": "user",
                "content": command
            }
        ]
    )
    return (completion.choices[0].message.content)

def processcommand(c):
    if "open google" in c.lower():
        webbrowser.open("https://www.google.com")
    elif "open youtube" in c.lower():
        webbrowser.open("https://www.youtube.com")
    elif "open facebook" in c.lower():
        webbrowser.open("https://www.facebook.com")
    elif "open instagram" in c.lower():
        webbrowser.open("https://www.instagram.com")
    elif "open linkden" in c.lower():
        webbrowser.open("https://www.linkden.com")
    elif c.lower().startswith("play"):
        song = c.lower().split(" ")[1]
        link = musiclibary.music[song]
        webbrowser.open(link)
    else:
        output = aiprocess(c)
        speak(output)

if __name__ == "__main__":
    speak("Insilization jarvis....")
    while True:
        r = sr.Recognizer()
        print("Reconizing....")
        try:
            with sr.Microphone() as source:
                print("Listening....")
                audio = r.listen(source, timeout=2, phrase_time_limit=1)

            word = recongnize.recognize_google(audio)

            if word.lower() == "jarvis":
                speak("ya")
                with sr.Microphone() as source:
                    print("jarvis activate.....")
                    audio = r.listen(source)
                    command = recongnize.recognize_google(audio)
                    processcommand(command)

        except Exception as e:
            print("error;{0}".format(e))             
'''