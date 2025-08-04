# for, while, do_while

to_loop = True

i=0
while to_loop:
    if i>10:
        to_loop=False
    print("i is", i)
    i=i+1

for i in range(0,10):
    print("For loop is", i)    

for i in range(0,1000,2):
    print("All even numbers", i)    

fruits=["Kiwi", "Pawpaw", "Orange"]

for fruit in fruits:
    print(fruit)