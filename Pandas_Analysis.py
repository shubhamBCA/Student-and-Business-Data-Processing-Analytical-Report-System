import pandas as pd

def add_column(df):
    df["total"]=df["maths"]+df["english"]+df["science"]
    df["Percentage"]=(df["total"]*100)/300
    df["grade"] = pd.cut(
        df["Percentage"],
        bins=[0, 35, 50, 60, 70, 80, 90, 100],
        labels=["F", "E", "D", "C", "B", "A", "A+"],
        include_lowest=True
    )
    return df

def dataset_overview(df):
    print()
    print(df.head())
    print(df.tail())
    print(df.describe())
    print(df.info())

def drop_column(df,col):
    print()
    df.drop(columns=col, inplace=True)

def rename_column(df,col1,col2):
    print()
    df[col2]=df[col1]
    df.drop(columns=col1, inplace=True)

def aboutStudent(df):
    df=add_column(df)
    avg=df["Percentage"].mean().round(2)
    print("Overall Average: ",avg)
    hi=df.loc[df["Percentage"].idxmax()]
    lo=df.loc[df["Percentage"].idxmin()]
    print(f"Highest/Lowest : {hi["Percentage"].round(2)}({hi["name"]}) / {lo["Percentage"].round(2)}({lo["name"]})")
    c=0
    for i in df["grade"]:
        if i=="F":
            c+=1

    print(f"Pass/Fail : {df.shape[0]-c} / {c}")
    return df

def data_Merge(df1,df2,byColumn):
    df=pd.merge(df1,df2,on=byColumn)
    return df