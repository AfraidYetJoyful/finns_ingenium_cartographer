# topandbottom
#
# Purpose: To find the maximum and minimum height elevations in our
# scans. Does this processing in batch form and the results are exported
# to an excel sheet.
#
# Precondition: The data must be in the form of an .obj file as this
# program specifically targets the vertex values specified in an .obj file.
# File path should point to a directory containing files and not point directly to
# a file. Export path exists and has correct file name and postfix.
#
# Postcondition: The intended output is made into an excel file
#
# Author: Jonathan Young
# Date: 3/23/24

import pandas as pd
import numpy as np
from pathlib import Path
import os.path

### USER INPUT REQUIRED ###

inPath = "C:/Users/Jonathan Young/Desktop/Objects/24/" # This is the directory that holds all the files to be analyzed
out_path = "C:/Users/Jonathan Young/Desktop/24 Object Files.xlsx" # This is the file path and name of the file that holds the processed information

### ACKNOWLEDGEMENTS ###

# 1. Found out how to go through directory by https://www.tutorialspoint.com/How-can-I-iterate-over-files-in-a-given-directory-in-Python

# 2. How to give headers to the output https://stackoverflow.com/questions/11106536/adding-row-column-headers-to-numpy-arrays

# 3. How to find the index of a specific character in a string https://stackoverflow.com/questions/2294493/how-to-get-the-position-of-a-character-in-python

### CODE SECTION ###

dir = os.listdir(inPath)
fname = []

# The directory length is the amount of files
dirLength = 0

# Go through the directory for each file and make a file path for each one. This is stored in the fnames list
# (Acknowledgement 1)
for root, d_names, f_names in os.walk(inPath):
    for f in f_names:
        fname.append(os.path.join(root, f))

        # The directory length is found by counting up
        dirLength += 1

# Make an np array with the correct amount of rows and columns
output = np.empty(shape = (dirLength, 7), dtype = 'object')

# Each column must also have a corresponding header 
# (Acknowledgement 2)
names = ['Bucket', 'Location', 'Top/Max', 'Bottom/Min', 'Combined mesh?', 'Combined with', 'Notes']

# For each file in the directory, go through and make an entry in the corresponding row and columns
for j in range(dirLength):

    # If the file name has "-" in it, it is a combined file
    if ("-" in f_names[j]):

        # Add "Y" to indicate that it is a combined file
        output[j, 4] = "Y"

        # Find the index of each "-" and keep it in a list
        # (Acknowledgement 3)
        a = [pos for pos, char in enumerate(f_names[j]) if char == '-']

        # String that holds the different buckets that are combined
        outString = ""

        for k in range(len(a)):

            # If this is the last "-", the program will take the string up to ".obj" and add it to the outstring
            if(k == len(a) - 1):

                start = a[k] + 1
                end = f_names[j].find(".obj")
                outString = outString + f_names[j][start:end] + " "
            # Otherwise, it will take up until the next "-" and add it to the outstring
            else:

                start = a[k] + 1
                end = a[k + 1]
                outString = outString + f_names[j][start:end] + ", "
            
        # The combined buckets are put into the correct column
        output[j, 5] = outString
    

    # To find the bucket name, first establish the bucket string with B
    bucket = "B"

    # If there is a dash in the name, only take up till the first dash. Then add it to the bucket string
    if ("-" in f_names[j]):

        end = f_names[j].find("-")
        bucket = bucket + f_names[j][0: end]
    # Otherwise, simply take the name up until ".obj" and then add it to the bucket string
    else:

        end = f_names[j].find(".obj")
        bucket = bucket + f_names[j][0:end]

    # Store the bucket name to the first column
    output[j, 0] = bucket

    # Import the a specific file from the directory
    df = pd.DataFrame(pd.read_csv(fname[j], sep = ' ', header = None))
    length = df[3].shape[0] - 1

    i = 0

    # Check for the verticies signified by "v" in the first column of the .obj file
    while (i < length):
        if (df.iloc[i + 2, 0] == "v"):
            df.loc[i + 2, 3] = float(df.iloc[i + 2, 3])
        else:
            endpoint = i + 2
            break
        i = i + 1

    # Data frame of vertex values only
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
    
    # Store the min and max in their respective columns
    output[j, 2] = round(max, 2)
    output[j, 3] = round(min, 2)

    # Progress report
    print("Program has finished file ", j + 1, "/", dirLength)

# Create a dataframe of the collect information with approrpriate headers
df_out = pd.DataFrame(output, columns = names)
df_out.to_excel(excel_writer = out_path)

# Notify the user that the porgram has ended
print("Finished")
print("Find output at: ", out_path)
print("Whoever is running this, good luck with the LiDAR Project!")