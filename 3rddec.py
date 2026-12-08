import sys
print("Hello world from python")
print(sys.version)


#variables
college="jject"
year=3
print(college, year)

#Conditional Statement
attendance=76
if attendance>=75:
    print("You can write the exam")
else:
    print("Attendance is low,cannot write the exam")

#Using array
topics=["library","exam","bus pass"]
for i in topics:
    print(i,end=" ")