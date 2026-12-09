#!/usr/bin/env python
# coding: utf-8

# #a=int(input("Enter  the number:"))
# b=int(input("Enter  the number:"))

# In[6]:


print("Sum=",a+b)
print("substractionb=",a-b)
print("Multiplication=",a*b)
print("Division=",a/b)


# In[1]:


a=int(input("Enter  the number:"))
b=int(input("Enter  the number:"))
c=int(input("Enter  the number:"))
print("Total=",a+b+c)
print("average=",(a+b+c)/3)


# In[4]:


a=int(input("Enter  the number:"))
print("multiplication table")
for i in range(1,11):
  print(i*a)


# In[6]:


a=int(input("Enter  the number:"))
b=int(input("Enter  the number:"))
c=int(input("Enter  the number:"))
if(a>b):
    large=a
elif(b>c):
     large=b
else:
    large=c
print(large)


# In[2]:


a=int(input("Enter  the number:"))
fact=1
for i in range(1,a+1):
   fact *=i
print(fact)


# In[7]:


a=int(input("Enter  the number:"))
if(a>=90):
    print("Grade:A")
elif(a>=80):
    print("Grade:B")
elif(a>=70):
    print("Grade:c")
elif(a>=60):
    print("Grade:D")
elif(a>=50):
    print("Grade:E")
else:
    print("failed")


# In[4]:


a = [1, 2, 3, 4, 5]
pos = []
for i in a:
    if i > 0:
        pos.append(i)
print(pos)


# In[7]:


number=[i for i in range(1,6)]
print(number)


# In[12]:


number=[i for i in range(1,11) if(i%2==0)]
print (number)


# In[16]:


n = int(input("Enter the number: "))
square = [x * x for x in range(1, n + 1)]
print(square)


# In[17]:


year = int(input("Enter a year: "))
if (year % 400 ==0) or (year % 4 ==0 and year % 100 !=0):
    print("leap year")
else:
    print("leap year")


# In[20]:


word = input("Enter a word: ")
vow=[i for i in word if i in "aeiouAEIOU"]
print(vow)


# In[21]:


word = input("Enter a word: ")
ordi=[ord(i) for i in word]
print(ordi)


# In[3]:


#prgm4
a=input("enter a line:")
words=a.split()
count={}
for word in words:
    if word in count:
        count[word] = count[word]+1
    else:
        count[word]=1
print(count)


# In[6]:


#prgm5
numbers=list(map(int,input("enter an integer: ").split()))
result=[]
for x in numbers:
    if x > 100:
       result.append("over")
    else:
        result.append(x)
print("Results",result)


# In[16]:


#prgm6
line=list(input("enter a name: ").split())
count=0
for i in line:
    for ch in i:
        if ch.lower() =="a":
            count = count+1
print("no.of occurance",count)


# In[23]:


#prgm 7
list1=list(map(int,input("enter an integer: ").split()))
list2=list(map(int,input("enter an integer: ").split()))
if len(list1)==len(list2):
    print("same length")
else:
    print("not same")
a = sum(list1)
b = sum(list2)
if a==b:
    print("both has same sum")
else:
    print("different sum")
common=[]
for x in list1:
    if x in list2:
        common.append(x)
if common:
    print ("common values:",common)
else:
    print ("no common value")


# In[1]:


#8
word=input("enter a line:")
first=word[0]
result =first + word[1:].replace(first,'$')
print("Result:",result)


# In[2]:


#9
text=input("enter a line:")
result =text [-1] + text [1:-1] + text[0]
print("modified String ",result)


# In[3]:


#10
r = int(input("Enter a radius: "))
area = 3.14 * r * r
print("area of circle",area)


# In[2]:


#11
a=int(input("Enter  the number:"))
b=int(input("Enter  the number:"))
c=int(input("Enter  the number:"))
if(a>b):
    large=a
elif(b>c):
     large=b
else:
    large=c
print(large)


# In[3]:


#12
file=input("Enter  the filename:")
ext=file.split(".")[-1]
print("Extension is:",ext)


# In[4]:


#13
file=input("Enter  the colour:")
c=file.split(",")
print(c[0])
print(c[-1])


# In[6]:


#14
n = int(input("Enter a number: "))
nn=(n*10)+n
nnn=(n*100)+nn
sum1=n+nn+nnn
print(sum1)


# In[9]:


#15
file1 = input("Enter the colours: ")
file2 = input("Enter the colours: ")
c = file1.split(",")
c2 = file2.split(",")
for i in range(len(c)):
    if c[i] not in c2:
        print(c[i])


# In[4]:


#16
str1 =input("Enter first String:")
str2 =input("Enter second String:")
new_str1 = str2[0] + str1[1:]
new_str2 = str1[0] + str2[1:]
result = new_str1 + "" + new_str2
print("Result:",result)


# In[10]:


#17
my_dict={'a':3,'b':1,'c':4,'d':2}
print("original Dictionary:",my_dict)
asc =dict(sorted(my_dict.items()))
print("ascending order:",asc)
desc =dict(sorted(my_dict.items(),reverse=True))
print("descending order:",desc)


# In[12]:


#18
fruit={'apple':5,'banana':2,'orange':8,'grape':3}
fruit2={'pineapple':9,'chikku':7,'mango':1,'watermelon':2}
fruit3=fruit | fruit2
print(fruit3)


# In[13]:


#19
a=int(input("Enter first number:"))
b=int(input("Enter second number:"))
gcd=1
for i in range(1,min(a,b)+1):
    if a%i== 0 and b %i ==0:
        gcd =i
        print("GCD:",gcd)


# In[14]:


#20
a=[12,13,14,15,16,17]
a=[x for x in a if x%2==0]
print(a)


# In[18]:


#21
a=list(map(int,input("enter an integer: ").split()))
print("list of numbers",a)
total=sum(a)
print("sum:",total)


# In[19]:


#22
fi=int(input("Enter first range:"))
la=int(input("Enter last range:"))
l =[]
for n in range (fi,la+1):
    if n>= 1000 and n <=9999:
        if all(int(d)%2==0 for d in str(n)):
            if int(n**0.5)**2 ==n:
                l.append(n)
print(l)


# In[3]:


#23
n=int(input("Enter first range:"))
for i in range(1,n+1):
    for j in range(i):
        print ("+",end= "")
    print()


# In[4]:


#24
s= input("enter a string:")
for i in s:
    if i not in s[:s.index(i)]:
        print(i,"=",s.count(i))


# In[7]:


#25
s= input("enter a string:")
if len(s) < 3:
    print(s)
elif s.endswith("ing"):
    print(s + "ly")
else:
    print(s + "ing")


# In[8]:


#26
words = input("Enter words: ").split()
longest = max(words, key=len)
print("Longest word: ", longest)
print("Length of longest word: ", len(longest))


# In[1]:


#27
n = 5
for i in range(1, n + 1):
    for j in range(i):
        print("*", end=" ")
    print()

for i in range(n - 1, 0, -1):
    for j in range(i):
        print("*", end=" ")
    print()


# In[2]:


#28
n = int(input("Enter a number: "))

print("Factors are:")

for i in range(1, n + 1):
    if n % i == 0:
        print(i)


# In[3]:


square = lambda x: x * x
print("Square:", square(5))
cube = lambda x: x * x * x
print("Cube:", cube(3))
largest = lambda a, b: a if a > b else b
print("Largest:", largest(10, 20))
even_odd = lambda x: "Even" if x % 2 == 0 else "Odd"
print("Number is:", even_odd(7))
square_area = lambda s: s * s
rectangle_area = lambda l, b: l * b
triangle_area = lambda b, h: 0.5 * b * h
print("Area of Square:", square_area(5))
print("Area of Rectangle:", rectangle_area(4, 6))
print("Area of Triangle:", triangle_area(4, 5))


# In[6]:


#31
class Rectangle:
    def __init__(self,length,breadth):
        self.length=length
        self.breadth=breadth
    def area(self):
        return self.length*self.breadth
    def perimeter(self):
        return 2*(self.length+self.breadth)
r1=Rectangle(10,5)
r2=Rectangle(8,6)
print("Rectangle 1 area:",r1.area())
print("Rectangle 1 perimeter:",r1.perimeter())

print("Rectangle 2 area:",r2.area())
print("Rectangle 1 perimeter:",r2.perimeter())

if r1.area()> r2.area():
    print("rectangle 1 area is high")
elif r1.area() < r2.area():
    print("rectangle 2 area is high")
else:
    print("Both are equal")


# In[1]:


#32
class Bank:
    def __init__(self, accno, name, acc_type, balance):
        self.accno = accno
        self.name = name
        self.acc_type = acc_type
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print("Deposited:", amount)

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print("Withdrawn:", amount)
        else:
            print("Insufficient balance")

    def display(self):
        print("Account Number:", self.accno)
        print("Name:", self.name)
        print("Account Type:", self.acc_type)
        print("Balance:", self.balance)

accno = int(input("Enter account number: "))
name = input("Enter name: ")
acc_type = input("Enter account type: ")
balance = int(input("Enter initial balance: "))

b1 = Bank(accno, name, acc_type, balance)

d = int(input("Enter deposit amount: "))
b1.deposit(d)

w = int(input("Enter withdrawal amount: "))
b1.withdraw(w)

b1.display()


# In[6]:


class a:
    def __init__(self, name):
        self.name = name
        print("Name:", self.name)
class b(a):
    def __init__(self, name, rollno):
        a.__init__(self, name)
        self.rollno = rollno
        print("Roll no:", self.rollno)
class c(b):
    def __init__(self, name, rollno, mark):
        b.__init__(self, name, rollno)
        self.mark = mark
        print("Mark:", self.mark)
s3 = c("sree", 101, 95)


# In[4]:


class a:
     def __init__(self,name):
            self.name=name
class b:
     def __init__(self,roll):
            self.roll=roll   
class c(a,b):
     def __init__(self,name,roll):
            a.__init__(self,name)
            b.__init__(self,roll)
     def display(self):
        print("Name:", self.name)
        print("roll no:", self.roll)
s1=c("sree",54)
s1.display()


# In[2]:


#33
class Rectangle:
    def __init__(self, length, width):
        self.__length = length
        self.__width = width
    def __lt__(self, other):
        area1 = self.__length * self.__width
        area2 = other.__length * other.__width
        return area1 < area2
l1 = float(input("Enter length of Rectangle 1: "))
w1 = float(input("Enter width of Rectangle 1: "))
l2 = float(input("Enter length of Rectangle 2: "))
w2 = float(input("Enter width of Rectangle 2: "))
r1 = Rectangle(l1, w1)
r2 = Rectangle(l2, w2)
if r1 < r2:
    print("Rectangle 1 has smaller area")
elif r2 < r1:
    print("Rectangle 2 has smaller area")
else:
    print("Both rectangles have equal area")


# In[3]:


#34
class Time:
    def __init__(self, hr, min, sec):
        self.__hr = hr
        self.__min = min
        self.__sec = sec
    def __add__(self, other):
        total_sec = self.__sec + other.__sec
        total_min = self.__min + other.__min
        total_hr = self.__hr + other.__hr
        total_min += total_sec // 60
        total_sec = total_sec % 60
        total_hr += total_min // 60
        total_min = total_min % 60
        return Time(total_hr, total_min, total_sec)
    def display(self):
        print(self.__hr, "hours", self.__min, "minutes", self.__sec, "seconds")
print("Enter first time:")
h1 = int(input("Enter hours: "))
m1 = int(input("Enter minutes: "))
s1 = int(input("Enter seconds: "))
print("\nEnter second time:")
h2 = int(input("Enter hours: "))
m2 = int(input("Enter minutes: "))
s2 = int(input("Enter seconds: "))
t1 = Time(h1, m1, s1)
t2 = Time(h2, m2, s2)
t3 = t1 + t2
print("\nSum of two times:")
t3.display()     


# In[6]:


#35
class Publisher:
    def __init__(self, publisher):
        self.publisher = publisher

    def display(self):
        print("Publisher:", self.publisher)
class Book(Publisher):
    def __init__(self, publisher, title, author):
        super().__init__(publisher)
        self.title = title
        self.author = author
    def display(self):
        print("Title:", self.title)
        print("Author:", self.author)
        print("Publisher:", self.publisher)
class Python(Book):
    def __init__(self, publisher, title, author, price, no_of_pages):
        super().__init__(publisher, title, author)
        self.price = price
        self.no_of_pages = no_of_pages
    def display(self):
        super().display()
        print("Price:", self.price)
        print("Number of Pages:", self.no_of_pages)
p = Python("sree Publishers", "Python Programming",
           "me", 12200, 30)
print("Python Book Details")
p.display()


# In[ ]:




