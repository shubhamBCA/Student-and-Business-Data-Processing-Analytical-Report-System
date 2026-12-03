import numpy as np
import pandas as pd
import math

from FilteringModule import *
from Numpy_Analysis import *

def dataCleaning(df):
    print("\n\t\t\t\t\tCleaning Summary")
    print(f"Number of rows before cleaning:{df.shape[0]}")
    print(f"Number of duplicate rows :{df.duplicated().sum()}")
    df.drop_duplicates(inplace=True)
    print(f"Missing values:",end=" ")
    for i in df.columns:
        if df[i].isnull().sum() > 0:
            print(f"{i}={df[i].isnull().sum()}",end=",")
    print()
    nu=0
    for i in df.select_dtypes(include='number').columns:
        if df[i].isnull().sum()>0:
            nu += df[i].isnull().sum()
            df[i]=df[i].fillna(df[i].median())

    print(f"Missing Numerical Filled: {nu}(strategy:Median)")
    nu = 0
    for i in df.select_dtypes(exclude='number').columns:
        if df[i].isnull().sum() > 0:
            nu += df[i].isnull().sum()
            df[i]= df[i].fillna('Unknown')
    print(f"Missing text Filled:{nu}('Unknown')")
    print(f"Number of rows after cleaning: {df.shape[0]}")
    for i in df.select_dtypes(exclude='number').columns:
        df[i]=df[i].str.upper()
        df[i]=df[i].str.strip()
    return df

    #filter_data(df,department__eq="CSE")
    #sort_data(df,["attendance_pct"],["ascending"])
    #top_bottom(df)
    #group_summary(df,["department","gender"],student_id="count",maths="sum")
    #frequen_categorical_analysis(df,"city")
    #cross_tab(df,"city","department")
    #numpyStatistics(df,["maths","english"])

def cleanData(df):
    df.drop_duplicates(inplace=True)
    for i in df.select_dtypes(include='number').columns:
        if df[i].isnull().sum() > 0:
            df[i] = df[i].fillna(df[i].median())
    for i in df.select_dtypes(exclude='number').columns:
        if df[i].isnull().sum() > 0:
            df[i] = df[i].fillna("Unknown")
    for i in df.select_dtypes(exclude='number').columns:
        df[i]=df[i].str.upper()
        df[i]=df[i].str.strip()
    l=["maths","english","science"]
    for i in l:
        for j in range(df.shape[0]):
            if df.loc[j, i] > 100:
                df.loc[j, i] = 100

            elif df.loc[j, i] < 0:
                df.loc[j, i] = abs(df.loc[j, i])
    return df

def cleanDataS(df):
    df.drop_duplicates(inplace=True)
    for i in df.select_dtypes(include='number').columns:
        if df[i].isnull().sum() > 0:
            df[i] = df[i].fillna(df[i].median())
    for i in df.select_dtypes(exclude='number').columns:
        if df[i].isnull().sum() > 0:
            df[i] = df[i].fillna(df[i].ffill())
    for i in df.select_dtypes(exclude='number').columns:
        df[i]=df[i].str.upper()
        df[i]=df[i].str.strip()

    for i in df.select_dtypes(include='number').columns:
        df[i] = abs(df[i])

    return df