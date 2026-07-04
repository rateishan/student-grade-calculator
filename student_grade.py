print("#################Enter Subject Marks######################")

sub1=int(input("Enter subject 1 mark:"))
sub2=int(input("Enter subject 2 mark:"))
sub3=int(input("Enter subject 3 mark:"))
sub4=int(input("Enter subject 4 mark:"))
sub5=int(input("Enter subject 5 mark:"))

def calculate_garde(average):
    
    if average >= 75:
        return "A"
    elif 75 > average >=65:
        return "B"
    elif 65> average>=55:
        return "C"
    elif 55> average>=35:
        return "S"
    else:
        return "F"

def total_marks():
    total=sub1+sub2+sub3+sub4+sub5
    average=total/5
    grade=calculate_garde(average)
    result=status(grade)
    print()
    print("===========================================================")
    print(f"Total marks:{total}")
    print(f"Average:{average}")
    print(f"Grade:{grade}")
    print(f"Status:{result}")
    print("===========================================================")

def status(grade):
     if grade != "F":
         return "PASS" 
     else:
         return "FAIL"

total_marks()