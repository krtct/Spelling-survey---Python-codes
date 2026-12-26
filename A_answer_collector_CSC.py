#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri Oct 16 13:58:54 2026

@author: kurtk
"""

import os

""" These lists below collect all of the spellings in the files separated by which word they are trying to spell.

    To avoid too much space being taken up, the code is programmed to first see whether a spelling already 
    exists in the list, and if it doesn't, it'll add it. """
    
""" You'll be asked to post the link to the directory of the files in the code when you start the code,
    and you can choose what spellings to look at by modifying the number in the
    last print function, 1 being amateur, et cetera."""

""" The spellings in the first list correspond with the first tested word, 'amateur', and so on, and so on..."""

list_1 = []

list_2 = []

list_3 = []

list_4 = []

list_5 = []

list_6 = []

list_7 = []

list_8 = []

list_9 = []

list_10 = []

list_11 = []

list_12 = []

list_13 = []

list_14 = []

list_15 = []

list_16 = []

list_17 = []

list_18 = []


lista = [list_1,list_2,list_3,list_4,list_5,list_6,list_7,list_8,list_9,list_10,list_11,list_12,list_13,list_14,list_15,list_16,list_17, list_18]


file_number = 0 #This is a way for the code to keep track of how many files that have been studied.

reply = input("Hello there! Please paste the directory link to the folder the files are in, no bracket at the end: ")

directory = os.fsencode(reply)
    
for file in os.listdir(directory): #This function goes through each txt.file in the folder
    filename = os.fsdecode(file)
    if filename.endswith(".txt"): 
        newstring = str(reply + '/' + filename)
        
        file_number += 1
        
        txt_file = open(newstring) #This opens a txt.file
        
        line_number = 0 #This is to keep track of what line we're on
        #It is also used to attach spellings to their corresponding list
        
        for spelling in txt_file: #This function will go line by line through the file
            
            existing_list_with_spellings = lista[line_number] 
            #This opens the corresponding list with all of the collected spellings for the word we're on
            
            if spelling in existing_list_with_spellings:
                line_number += 1
                # i.e. move on to the next line, do nothing
                
            else: #if the spelling doesn't already exist in the list...
            
                lista[line_number].append(spelling)
                line_number += 1
                #i.e. add the spelling to the list, and move on

    else: #This is to stop any other files from entering the program
        continue
    

""" Once the code has collected all of the spellings, we can print them and copy
    them into whatever excel or sheets documents we want.
    
    Decide what spellings you want to look at by modifying the number below."""

print("Which word do you collect spellings for? 1 = amateur, 2 = cancelled, et cetera.")
print("The numbers go from 1 to 18, 18 being the last word 'licence'.")
numba = input("Write a number to retrieve those spellings:  ")
nn = int(numba) - 1

for x in lista[nn]:
    print(x)
    

