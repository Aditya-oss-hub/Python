#dictionaries are mutable and can be changed
marks={"Aditya":33,
       "Sumit":23,
       "Ravi":10,
       "list":[12,10,9,23]
       }
print(marks.keys())
print(marks.items())
print(marks.values())
marks.update({"Aditya":89,"Jayesh":0})
print(marks)
print(marks.get("Aditya2")) #prints none if the key value is not present
print(marks["Aditya2"])# returns an error as value is not persent in dict
