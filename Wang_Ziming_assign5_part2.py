#Ziming Wang, 10/10/25, Section 012, wangziming_assign5_problem2.py
import random
name_list = []
def select(num_case):
    rand_judge = []
    for j in range(1, num_case+1):
        print("** Case", j, "Justices **")
        rand_judge = random.sample(name_list, 4)
        print("Chief Justice:", rand_judge[0])
        print("Associate Justices:", rand_judge[1]+",", rand_judge[2]+",", rand_judge[3])
        print("")

        
num_case = int(input("How many cases are there?: "))
while num_case <= 0:
    print("Invalid number of vases, please enter a positive integrer.")
    num_case = int(input("How many cases are there?: "))
print("")
for i in range(1, 11):
    print("Enter Info for Appellate Court Judge #"+str(i))
    name = input("Name: ")
    while name == "":
        print("Invalid input. Please enter at least one character for a name.")
        name = input("Name: ")
    name_list.append(name)
    year = int(input("Start Year: "))
    while year < 0:
        print("Invalid year, please enter a positive integer")
        year = int(input("Start Year: "))
            

print("")
print("*****************")
print("** CASE PANELS **")
print("*****************")
print("")

select(num_case)
