print("Hello")

age = 23
print(age)

print(type(age))


list1 = [1,2,3,4]
print(list1)

list1.append(6)
print(list1)

tup = (2,3,4,5,6)
print(type(tup))
print(tup)
print(type(tup))

set1 = {2,3,4,5,6,7}
print(set1)
print(type(set1))

dict = {
  "name" : "Shubh",
   "age" : 23
        }
print(dict)
print(type(dict))

a = 12
b = 20
res = a+b
print(res)
print(a-b)
print(a%b)
print(a**b)

a = 20.4
b = 4 
print(a//b)

res = a<=b
print(res)

num = 15
if(num<18 and num>10):
    print("You can play")

if(num>=15 or num>18):
    print("You can go outside")  


num = 20 
num += 5
print(num)   

num = 3
num = -4
print(num)

a = 10
b = 10
print(a is not b)
 
a = 10
b = 9
print(a is not b) 

list1 = [1,2,3,4,5]
res1 = 6 in list1
print(res1)

res2 = 20 not in list1
print(res2)

marks = 90 
if marks >= 90:
   print("Grade A")

elif marks == 85:
    print("Grade B")

elif marks <80:
    print("Grade C")

else :
    print("Grade D")


for i in range(5):
    print(i)    


  
