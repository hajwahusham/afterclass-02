x = int(input("enter a number (x): "))
y = int(input("enter a number (y): "))
z = int(input("enter a number (z): "))

x,y,z = y,z,x
'''
multi-line swap
temp = x
x = y
y = z
z = temp
'''

print("value of x: ", x)
print("value of y: ", y)
print("value of z: ", z)