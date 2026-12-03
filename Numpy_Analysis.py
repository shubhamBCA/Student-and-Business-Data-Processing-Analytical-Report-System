import numpy as np
from Pandas_Analysis import *

def numpyStatistics(df,sub):
    print()
    marks=df[sub].to_numpy()
    print("Shape of Array",marks.shape)
    print("Total marks by subjects:",end=" ")
    for i in range(len(sub)):
        print(f"{sub[i]}={marks[0:,i:i+1].sum()}",end=" ")
    print("\nMean marks by subjects:", end=" ")
    for i in range(len(sub)):
        print(f"{sub[i]}={marks[0:, i:i + 1].mean().round(2)}", end=" ")
    print("\nMedian marks by subjects:", end=" ")
    for i in range(len(sub)):
        print(f"{sub[i]}={np.median(marks[0:, i:i + 1])}", end=" ")
    print("\nStandard Deviation marks by subjects:", end=" ")
    for i in range(len(sub)):
        print(f"{sub[i]}={marks[0:, i:i + 1].std().round(2)}", end=" ")
    print("\nMaximum marks by subjects:", end=" ")
    for i in range(len(sub)):
        print(f"{sub[i]}={marks[0:, i:i + 1].max().round(2)}", end=" ")
    print("\nMinimum marks by subjects:", end=" ")
    for i in range(len(sub)):
        print(f"{sub[i]}={marks[0:, i:i + 1].min().round(2)}", end=" ")
    print("\n25th Percentile marks by subjects:", end=" ")
    for i in range(len(sub)):
        print(f"{sub[i]}={np.percentile(marks[0:, i:i + 1],25).round(2)}", end=" ")
    print("\n50th Percentile marks by subjects:", end=" ")
    for i in range(len(sub)):
        print(f"{sub[i]}={np.percentile(marks[0:, i:i + 1], 50).round(2)}", end=" ")
    print("\n75th Percentile marks by subjects:", end=" ")
    for i in range(len(sub)):
        print(f"{sub[i]}={np.percentile(marks[0:, i:i + 1], 75).round(2)}", end=" ")
    print("\nPercentage marks by subjects:", end=" ")
    for i in range(len(sub)):
        print(f"{sub[i]}={((marks[0:,i:i+1].sum()*100)/(len(marks)*100)).round(2)}%", end=" ")
    add_column(df)
    return normalize(marks)

def normalize(marks):
    print()
    print("Scaling between 0 and 1 of marks:")
    lo,hi=marks.min(), marks.max()
    sca=(marks-lo)/(hi-lo)
    print(sca)
    arr_attri(marks)


def arr_attri(marks):
    print()
    print("Shape of Array:",marks.shape)
    print("Dimension of Array:",marks.ndim)
    print("Type of Array:",marks.dtype)
    print("Size of Array:",marks.size)

