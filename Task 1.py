def add(a,b):
        return a+b
def subract(a,b):
        return a-b
def multiply(a,b):
        return a*b
def divide(a,b):
        if b==0:
           return " cannot divide"
        return a/b
flag =True
while flag:
  a=int(input("enter any number :"))
  b=int(input("enter any number : "))
  print("1.addition")
  print("2. subraction")
  print("3.multiplication")
  print("4.division")
  print("5.exit")
  ch=int(input("enter your choice :"))
  if(ch==1):
        print(add(a,b))
  elif(ch==2):
       print(subract(a,b))
  elif(ch==3):
       print(multiply(a,b))
  elif(ch==4):
       print(divide(a,b))
  elif(ch==5):
        flag=False
  else:
      print("Invalid choice!")
