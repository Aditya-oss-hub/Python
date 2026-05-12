#if elif else ladder statement
 
age=int(input("Enter your age:"))
if(age<=18):
    print("you are below 18.")
elif(age<=0):
    print("youre entering wrong age or invalid age")
elif(age>=100):
    print("congrats on your century")
else:
    print("you are above 18.")
print("Programs ends")