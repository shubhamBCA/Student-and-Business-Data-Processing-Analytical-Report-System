from datetime import date
from DataLoading import *
from DataCleaning import *
from Pandas_Analysis import *
from FilteringModule import *
from Generate_Data import *

l1="="*60
l2="-"*60
def header(title,c):
    print(f"{c}\n\t\t  {title}\n{c}")

def department(df):
    header("\t\tDepartment Summary",l2)
    r=filter_by_depart(df)
    print(r)

def revenue(df):
    header("\t\tRevenue Summary",l2)
    revenue_filter(df)


def scorer(df,n):
    header("\t\tTop 3 Students",l2)
    top_Scorer(df,n)

def attendance_concern(df):
    header("\t\tAttendance Concerns (<75%)",l2)
    atte_boundary(df)

def imp_insight(df):
    r=filter_by_depart(df)
    re=r.loc[r["Avg"].idxmax()]
    print(f"* {re.name} has the highest department average {re["Avg"].round(2)}")
    c=fail_least_sub(df)
    print(f"* {round(c,2)}% of students failed atleast one subject ")

def insight(df):
    header("\t\t\tInsights",l2)
    imp_insight(df)

def salesinsights(df):
    header("\t\tSales insights",l2)
    r=filter_product(df)
    re=r.loc[r["Rev"].idxmax()]
    rs=r.loc[r["Rev"].idxmin()]
    print(f"Best Product: {re.name}({re["Rev"]})")
    print(f"Worst Product: {rs.name}({rs["Rev"]})")
    df["order_date"] = pd.to_datetime(df["order_date"])
    df["Month"] = df["order_date"].dt.month_name()
    r=filterMonth(df)
    re=r.loc[r["Rev"].idxmax()]
    print(f"Best Month: {re.name}-2026")
    return df




def student_Report():
    df=None
    while True:
        if df is not None:
            break
        #path=input("Enter the path of the student.csv file: ")
        df=load_dataset(path="Data/students.csv")
    df=cleanData(df)
    header(f"Student Performance Report({date.today()})",l1)
    print("Total students analysed: ",df.shape[0])
    df=aboutStudent(df)
    print()
    department(df)
    print()
    scorer(df,3)
    print()
    attendance_concern(df)
    print()
    insight(df)
    print()
    export_csv(df,"Output/student_report.csv")


def sales_Report():
    df=None
    while True:
        if df is not None:
            break
            # path=input("Enter the path of the student.csv file: ")
        df = load_dataset(path="Data/sales.csv")
    df = cleanDataS(df)
    header(f"Sales Summary Report({date.today()})", l1)
    print(f"Total orders : {df.shape[0]}")
    df["Revenue"]=df["quantity"]*df["unit_price"]
    print(f"Total Revenue : {df["Revenue"].sum()}")
    print(f"Average Order Value: {df["Revenue"].sum()/df.shape[0]}")
    revenue(df)
    df=salesinsights(df)
    print()
    export_csv(df,"Output/sales_report.csv")






