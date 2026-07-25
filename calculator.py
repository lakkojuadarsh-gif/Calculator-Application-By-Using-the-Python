# This is Calculatpr application build by the pyhton


num_1 = int(input("Enter Your First Number:"))
num_2 = int(input("Enter Your Second Number:"))

# so we have gave the code for the two numbers where user need to type

# now we need to give the input for the operator

op = (input("Select Your Operator:"))

# now we have gave the input for selecting the operator + , - , * , /

# now we need to write the application code 

if op == "+" :
    print(f"The Addition of 2 numbers is {num_1+num_2}")
elif op == "-":
    print(f"The Subtraction of 2 numbers is {num_1-num_2}")    
elif op == "*":
    print(f"The multiplication of 2 numbers is {num_1*num_2}")
elif op == "/":
    print(f"The division of the 2 numbers is {num_1/num_2}")

# if you gave the such operator which is not present here then we need to use the else operaator
else:
    print("Invalid Operator Check You Operator") 
#This is the entire code of the calculator application          