# topandbottom
#
# Purpose: To find the maximum and minimum height elevations in our
# scans. Does this for one file only and does not export the result.
# Instead, the result is printed.
#
# Precondition: The data must be in the form of an .obj file as this
# program specifically targets the vertex values specified in an .obj file.
# Update the file path to be directed to the correct file.
#
# Postcondition: The max and min are printed out.
#
# Author: Jonathan Young
# Date: 3/23/24

import pandas as pd
import numpy as np
from pathlib import Path
import os.path

### USER INPUT ###

# Directory for the file. Must end in .obj
full_path = "C:/Users/Jonathan Young/Desktop/Objects/018980.obj"

### CODE SECTION ###

df = pd.DataFrame(pd.read_csv(full_path, sep=' ', header=None))

# endpoint is the length of the column containing the z coordinates
length = df[3].shape[0] - 1

# Each value in an .obj file contains a command on the left most
# column called an object specification. 
# Learn more here: https://all3dp.com/2/obj-file-format-simply-explained/
# We only care about the vertex object specification which is denoted by v.
# Using a while loop, we can comb through the left most column and convert
# the corresponding z coordinates to float values. After which, we take the
# end of the vertex values so that we may create a data frame of only
# vertex values.

i = 0

while (i < length):
    if (df.iloc[i + 2, 0] == "v"):
        df.loc[i + 2, 3] = float(df.iloc[i + 2, 3])
    else:
        endpoint = i + 2
        break
    i = i + 1

# Data frame of vertex values
zCoordinate = df.iloc[2:endpoint, 3]

# Initialize variables
min = zCoordinate.iloc[0]
max = zCoordinate.iloc[0]
i = 0

# This while loop finds the minimum and the maximum. If the max is
# smaller than the current element, it is replaced. If the min is
# greater than the current element, it is replaced. This repeats
# until it has gone through every element.
while (i < zCoordinate.shape[0]):
    if (max < zCoordinate.iloc[i]):
        max = zCoordinate.iloc[i]
    if (min > zCoordinate.iloc[i]):
        min = zCoordinate.iloc[i]
    
    i = i + 1

print(full_path)

print("Maximum is: ")
print(max)

print()

print("Minimum is: ")
print(min)