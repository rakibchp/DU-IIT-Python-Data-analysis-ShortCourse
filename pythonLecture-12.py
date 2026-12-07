source = open("./source/source.txt", "r")
target = open("./source/target.txt", "w")

# using loop
for line in source:
    target.write(line)

source.close()
target.close()


# with open (file_name, mode) as file:

___________________________________________
with open("./source/source.txt", "r") as file:
    data = file.read()
    print(data)

with open("./source/target.txt", "w") as file:
    file.write(data)
    print(data)

# learning library panda
-------------------------------------------------------------------------
import os

#exists function --> returns boolean
result = os.path.exists("./source/target.txt")
test = os.path.exists("./source/targetFile.txt")
print(result)
print(test)

#If file name wrong, no file exist error will show

-----------------------------------------------------------------------
import os

# os.listdir("./source/source.txt")
listOfSource =os.listdir("./source")
list =os.listdir(".")
print(list)
print(listOfSource)

# print using loop
for file in listOfSource:
    print(file)

    # copy these list into new file
    sourceList = open("./source/sourcelist.txt", "w")
    sourceList.write(file +"\n")
    sourceList.close
-------------------------------------------------------------------
import os

search = os.listdir(".")
for file in search:
    if file.endswith(".py"):
        print(file + "\n")

#task : 5 exercise at home
# next target pandas
# dataframe -df / .csv --> Comma Separated values
# id, name, class, address, blood-group
# 1, Ananta Zalil, 3, Borishal, A+
# conversion from csv to dataframe
# traverse data anomally
# detect empty fields 
# statistical analysis