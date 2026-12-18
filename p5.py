roll = {101,105,102,101,108,105,110}
print(roll)

employees = [
    (101,'Alice',500),
    (102,'sits', 5000),
    (103,'hey', 40000),
]

id = int(input("enter id: "))
found = False

for employee in employees:
    employee_id = employee[0]
    if(employee_id==id):
        print("Id: ", employee[0])
        print("name: " , employee[1])
        print("salary: " ,employee[2])

        found = True
        break

if(found==False):
    print("blah")