from Report import *
from DataLoading import *
y=""
while True:
    if y.upper()=="Y":
        print("Exit Successfully")
        break
    print("Press 1 for Student Performance Report")
    print("Press 2 for Business Report")
    print("Press 3 both Report")
    print("Press 4 for Data Quality Report")
    print("Press y to Exit")
    y=input("Enter your choice: ")
    if y=="1":
        student_Report()
    elif y=="2":
        sales_Report()
    elif y=="3":
        student_Report()
        sales_Report()
    elif y=="4":
        print("press 1 for student data quality report")
        print("press 2 for sales data quality report")
        print("press x for back")
        y=input("Enter your choice: ")
        if y=="1":
            dataqualitySt()
        elif y=="2":
            dataqualityS()


print("Process Completed")

