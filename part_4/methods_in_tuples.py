a=(20,13,"harry.","Aditya",30.0,24.43)
no=a.count(20)
print(no)
index=a.index("Aditya")
print(index)

#it concatenates the tuples
tuple1=(1,2,3,4,5,6)
tuple2=(6,7,8,9,0)
concatenate = tuple1 + tuple2
print(concatenate)

#it repeats the tuples for the given number of times
repeated_tuples=tuple1*3
print(repeated_tuples)

print(20 in a)#returns true cuz 20 is present in the tuple a