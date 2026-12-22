name = "Hello1"
name = "Hello2"
name = """"Hello3"""
name = """hello4"""


# we cant direclty add integer in any string. to achieve this we need to explicitly convert integer into String using str()

print(str(23) + name)

# String multiplication
a = name * 3
print(a)
# String formatting
name = "talha"
age = 20
b = "Name :{}, Age: {}".format(name, age)
print(b)
# using f-String
c = f"Name :{name}, Age: {age}"
print(c)


# counting upper case charachters eg. ThisIsAString
a = "ThisIsAString"
count = 0
for c in a:
    if ord("A") <= ord(c) and ord("Z") >= ord(c):
        count = count + 1
print(count)

# printing patterns
for i in range(3):
    print("*" * i)


# boolean
a = True
a = False
#
print(False + False)  # 0
print(True + True)  # 2
print(True * True)  # 1
print(True - True)  # 0
print(True - False)  # 1
print(False / True)  # 0.0
# print(True / False)  # (division error)


x = 23
if x == True:
    print("THIS IS IF")
else:
    print("THIS IS IF-ELSE")


# as we know the python is the wrapper of c language and there was not booleans in  older/legacy C language so zero is treated as Flase and any non-zero value like (1,-5,42 or empty ) treated as True
# for Example
# if we do like below in C it will runs loop infinitly
#  for(;;)
# or
# while(23){
#   printf("infinite loop")
# }
# or
# if(23){
#  // this block will execute because non-zero means true in C
# }
# that's why python behaves like this when we compare integer 1 with True it returns True and 0 return Faslse and also true+true = 2 and false+false=0
# because under the hood true= 1 and false =0
# In Python, the bool class is literally a subclass of int (issubclass(bool, int) is True).




# Binary types
