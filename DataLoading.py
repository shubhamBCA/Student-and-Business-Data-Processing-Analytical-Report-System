import pandas as pd
from DataCleaning import *

def data_info(df):
  print("\t\t\tShape of Dataframe:\n")
  print(df.shape)
  print("\n\t\t\tColumns of Dataframe:\n")
  print(df.columns)
  print("\n\t\t\tData type of Dataframe:\n")
  print(df.dtypes)
  print("\n\t\t\tFirst Five Rows of Dataframe\n",)
  print(df.head())


def load_dataset(path):
  try:
    df = pd.read_csv(path)
  except FileNotFoundError:
    print("File not found")
    return None
  except pd.errors.EmptyDataError:
      print(f"File is Empty:{path}")
      return None
  return  df

def dataqualitySt():
  df=load_dataset(path="Data/students.csv")
  df=dataCleaning(df)

def dataqualityS():
  df=load_dataset(path="Data/sales.csv")
  df=dataCleaning(df)














