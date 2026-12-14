# loops in python
# 1. for loop
# 2. while loop
# 1.condition style
# for loop example
for i in range(5):
    print(i)

# while loop example
n = 0
while n < 5:
    print(n)
    n += 1      


# break -exit from loop
# continue-ignore the current iteration and move to the next step

pin="1234"
n=0
max=3

while(n < max):
    pin1=input("enter pin:")
    n=n+1
    if str(pin) == pin1:
        print("Correct PIN")
        break
    else:
        print("Incorrect PIN")
       
        


# 2.collection style loop
# for variable in input collection:
# <code block>
# for in-keywords
for var in 'python':
    print('var value',var)




s = '123456789'
total = 0
for digit in s:
    total += int(digit)

    
print(total)  # 45

