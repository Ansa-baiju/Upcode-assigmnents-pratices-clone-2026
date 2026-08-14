# #expontential 2^3=2*2*2=2**3
#exp(2,3)=
#user input data b and e
b=int(input("Enter the base value : "))
p=int(input("Enter the exponent value : "))
def exp(b,p):#exp(2,3)
    if p==0:
        return 1
    else:
        return b*exp(b,p-1)
    
# Call the function and store the result r
r=exp(b,p)
# Display the output
print(f'Expontional of {b}^{p}:{r}')



# #factorial #5=5*4*3*2*1
f=int(input("Enter the number : "))
def fact(f):
    if f==1:
        return 1
    else:
        return f*fact(f-1)#5*fact(4)=5*4*3*2*1
factorial=fact(f)
# Display the output
print(f"Factorial of {f} :{factorial}")

#calculate the square root 
#4^1/2=4^0.5
s = float(input("Enter a number : "))
def square_root(n):
    if n < 0:
        return "Error:the square root cannot be negative number."
    else:
    # ** 0.5 calculates the square root
         return n ** 0.5

# Call the function and store the result
result = square_root(s)

# Display the output
print(f"The square root of {s} is: {result}")
    