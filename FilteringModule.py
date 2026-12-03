import pandas as pd
def filter_data(df,**condition):
    ops = {"eq": lambda s, v: s == v,
           "ne": lambda s, v: s != v,
           "gt": lambda s, v: s > v,
           "ge": lambda s, v: s >= v,
           "lt": lambda s, v: s < v,
           "le": lambda s, v: s <= v,
           "in": lambda s, v: s.isin(v)
           }
    col=[]
    data=df.copy()
    for key,value in condition.items():
        if "__" in key:
           col=key.split("__")
        else:
           col.append(key)
           col.append("eq")
        try:
         data = data[ops[col[1]](df[col[0]],value)]
        except KeyError:
            print(f"{col[0]} not found in DataFrame")
            return None
    print(data)

def sort_data(df,columns,order):
    for i in range(len(order)):
        if order[i].lower()=="ascending":
            order[i]=True
        else:
            order[i]=False
    try:
       print(df.sort_values(by=columns, ascending=order))
    except KeyError:
        print(f"{columns} not found in DataFrame")

def top_bottom(df,n=5):
    print(df.head(n))
    print(df.tail(n))

def group_summary(df,columnby,**aggre):
    try:
        print(df.groupby(columnby).agg(aggre))
    except KeyError:
        print(f"{columnby,aggre.keys()} not found in DataFrame")

def frequen_categorical_analysis(df,columns):
    try:
        t=[]
        print()
        if type(columns)==str:
            t.append(pd.Series(df[columns]))
            count = t[0].value_counts()
            percentage = t[0].value_counts() / t[0].value_counts().sum()
            print(pd.DataFrame({"count": count, "percentage": percentage}))
            print(f"Most common {columns}:{t[0].value_counts().idxmax()}")
            print(f"Least common {columns}:{t[0].value_counts().idxmin()}")

        else:
            for i in columns:
                t.append(pd.Series(df[i]))
                count=t[0].value_counts()
                percentage=t[0].value_counts()/t[0].value_counts().sum()
                print(pd.DataFrame({"count":count,"percentage":percentage}))
                print(f"Most common {i}:{t[0].value_counts().idxmax()}")
                print(f"Least common {i}:{t[0].value_counts().idxmin()}")

    except KeyError:
        print(f"{columns} not found in DataFrame")

def cross_tab(df,column1,column2):
    print()
    try:
        print(pd.crosstab(df[column1],df[column2]))
    except KeyError:
        print(f"{column1} and {column2} not found in DataFrame")


def filter_by_depart(df):
    return df.groupby("department").agg(Students=("student_id","count"),Avg=("Percentage","mean"),Scorer=("name", lambda x: x.loc[df.loc[x.index, "Percentage"].idxmax()]))

def top_Scorer(df,n):
    res=df.sort_values(by=["Percentage"], ascending=False).head(n).reset_index(drop=True)
    for i in range(n):
      print(f"{i+1}. {res["name"].iloc[i]} {res["Percentage"].iloc[i].round(2)} {res["grade"].iloc[i]}" )

def atte_boundary(df):
    res=df[df["attendance_pct"]<75]
    c=1
    for i in res.index:
        print(f"{c}. {res["name"][i]} {res["attendance_pct"][i]}%")
        c+=1

def fail_least_sub(df):
    c=0
    for i in range(len(df)):
        if df["maths"][i]<35:
            c+=1
        elif df["science"][i]<35:
            c+=1
        elif df["english"][i]<35:
            c+=1
    return (c*100)/df.shape[0]

def revenue_filter(df):
    r=df.groupby("region").agg(RevenueByRegion=("Revenue","sum") )
    print(r)
    r = df.groupby("category").agg(RevenueByCategory=("Revenue", "sum"))
    print()
    print(r)

def filter_product(df):
    return df.groupby("product").agg(Rev=("Revenue","sum") )

def filterMonth(df):
    return df.groupby("Month").agg(Rev=("Revenue","sum") )





