#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Nov 16 15:47:02 2026

@author: kurtk
"""

""" Hello! This function is adapted to tests concerning French spelling points,
    like collecting French spelling points and spelling accuracy points,
    collecting French spelling points and British spelling points,
    and collecting spelling accuracy points and British spelling points IF
                    the words catalogue, theatre, and omelette were excluded from the test.
                    
    You will be given options about which scores to collect."""

import os

list_of_scores = []

reply = input("Hello there! Please paste the directory link to the folder the files are in, no bracket at the end: ")

r = str(reply)

directory = os.fsencode(r)

""" These below functions are designed for each tested spelling in the study.
    It rewards each spellings with two scores: one point for being British,
    and one point for being accurately spelled. """

def w_0(spelling, test_choice_number):
    spelling_string = str(spelling)
    spelling_points = 0
    british_spelling_points = 0
    french_spelling_points = 0
    if 'amateur' in spelling_string:
        spelling_points += 1
    if 'teur' in spelling_string:
        french_spelling_points += 1
    if test_choice_number == "0":
        return [french_spelling_points, 0, 0]
    if test_choice_number == "1":
        return [french_spelling_points, 0, 0]
    if test_choice_number == "2":
        return [french_spelling_points, spelling_points, british_spelling_points]


def w_1(spelling, test_choice_number):
    spelling_string = str(spelling)
    spelling_points = 0
    british_spelling_points = 0
    if 'll' in spelling_string:
        british_spelling_points += 1
    if 'cancelled' in spelling_string or 'canceled' in spelling_string:
        spelling_points += 1
    return [0, spelling_points, british_spelling_points]
    
    
def w_2(spelling, test_choice_number):
    spelling_string = str(spelling)
    spelling_points = 0
    british_spelling_points = 0
    if 'ou' in spelling_string:
        british_spelling_points += 1
    if 'neighbour' in spelling_string or 'neighbor' in spelling_string:
        spelling_points += 1
    return [0, spelling_points, british_spelling_points]

    
def w_3(spelling, test_choice_number):
    spelling_string = str(spelling)
    spelling_points = 0
    british_spelling_points = 0
    if 'sa' in spelling_string:
        british_spelling_points += 1
    if 'organization' in spelling_string or 'organisation' in spelling_string:
        spelling_points += 1
    return [0, spelling_points, british_spelling_points]
    
def w_4(spelling, test_choice_number):
    spelling_string = str(spelling)
    spelling_points = 0
    british_spelling_points = 0
    french_spelling_points = 0
    if 'gue' in spelling_string:
        british_spelling_points += 1
        french_spelling_points += 1
    if 'catalog' in spelling_string or 'catalogue' in spelling_string:
        if 'cataloge' in spelling_string:
            spelling_points += 0
        else:
            spelling_points += 1
    if test_choice_number == "0":
        return [french_spelling_points, 0, 0]
    if test_choice_number == "1":
        return [french_spelling_points, 0, 0]
    if test_choice_number == "2":
        return [0,0,0]
    
def w_5(spelling, test_choice_number):
    spelling_string = str(spelling)
    spelling_points = 0
    british_spelling_points = 0
    if 'py' in spelling_string:
        if 'pya' not in spelling_string:
            british_spelling_points += 1
    if 'pyjamas' in spelling_string or 'pajamas' in spelling_string:
        spelling_points += 1
    return [0, spelling_points, british_spelling_points]
    

def w_6(spelling, test_choice_number):
    spelling_string = str(spelling)
    spelling_points = 0
    british_spelling_points = 0
    if 'ou' in spelling_string:
        british_spelling_points += 1
    if 'moulding' in spelling_string or 'molding' in spelling_string:
        spelling_points += 1
    return [0, spelling_points, british_spelling_points]
   
def w_7(spelling, test_choice_number):
    spelling_string = str(spelling)
    spelling_points = 0
    british_spelling_points = 0
    if 'surveillance' in spelling_string:
        spelling_points += 1
    return [0, spelling_points, british_spelling_points]

def w_8(spelling, test_choice_number):
    spelling_string = str(spelling)
    spelling_points = 0
    british_spelling_points = 0
    if 's' in spelling_string:
        british_spelling_points += 1
    if 'cozy' in spelling_string or 'cosy' in spelling_string:
        spelling_points += 1
    return [0, spelling_points, british_spelling_points]

def w_9(spelling, test_choice_number):
    spelling_string = str(spelling)
    spelling_points = 0
    british_spelling_points = 0
    french_spelling_points = 0
    if 'tre' in spelling_string or 'hre' in spelling_string:
        british_spelling_points += 1
        french_spelling_points += 1
    if 'theatre' in spelling_string or 'theater' in spelling_string:
        spelling_points += 1
    if test_choice_number == "0":
        return [french_spelling_points, 0, 0]
    if test_choice_number == "1":
        return [french_spelling_points, 0, 0]
    if test_choice_number == "2":
        return [0,0,0]
    
def w_10(spelling, test_choice_number):
    spelling_string = str(spelling)
    spelling_points = 0
    british_spelling_points = 0
    if 'aluminium' in spelling_string or 'aluminum' in spelling_string:
        spelling_points += 1
    return [0, spelling_points, british_spelling_points]

def w_11(spelling, test_choice_number):
    spelling_string = str(spelling)
    spelling_points = 0
    british_spelling_points = 0
    if 'll' in spelling_string:
        british_spelling_points += 1
    if 'traveller' in spelling_string or 'traveler' in spelling_string:
        spelling_points += 1
    return [0, spelling_points, british_spelling_points]
    
def w_12(spelling, test_choice_number):
    spelling_string = str(spelling)
    spelling_points = 0
    british_spelling_points = 0
    if 'grey' in spelling_string:
        british_spelling_points += 1
    if 'grey' in spelling_string or 'gray' in spelling_string:
        spelling_points += 1
    return [0, spelling_points, british_spelling_points]

def w_13(spelling, test_choice_number):
    spelling_string = str(spelling)
    spelling_points = 0
    british_spelling_points = 0
    if 'si' in spelling_string or 'sy' in spelling_string:
        british_spelling_points += 1
    if 'analysing' in spelling_string or 'analyzing' in spelling_string:
        spelling_points += 1
    return [0, spelling_points, british_spelling_points]

def w_14(spelling, test_choice_number):
    spelling_string = str(spelling)
    spelling_points = 0
    british_spelling_points = 0
    if 'ou' in spelling_string:
        british_spelling_points += 1
    if 'behaviour' in spelling_string or 'behavior' in spelling_string:
        spelling_points += 1
    return [0, spelling_points, british_spelling_points]

def w_15(spelling, test_choice_number):
    spelling_string = str(spelling)
    spelling_points = 0
    british_spelling_points = 0
    french_spelling_points = 0
    if 'tte' in spelling_string:
        british_spelling_points += 1
        french_spelling_points += 1
    if 'omelette' in spelling_string:
        spelling_points += 1
    else:
        if 'omelet' in spelling_string:
            if 'omelett' not in spelling_string:
                spelling_points += 1
    if test_choice_number == "0":
        return [french_spelling_points, 0, 0]
    if test_choice_number == "1":
        return [french_spelling_points, 0, 0]
    if test_choice_number == "2":
        return [0,0,0]
        

def w_16(spelling, test_choice_number):
    spelling_string = str(spelling)
    spelling_points = 0
    british_spelling_points = 0
    if 'marriage' in spelling_string:
        spelling_points += 1
    return [0, spelling_points, british_spelling_points]
    
def w_17(spelling, test_choice_number):
    spelling_string = str(spelling)
    spelling_points = 0
    british_spelling_points = 0
    if 'nc' in spelling_string:
        if 'nce' in spelling_string:
            british_spelling_points += 1
        else:
            if 'licenc' in spelling_string:
                if 'cs' not in spelling_string:
                    if 'cu' not in spelling_string:
                        british_spelling_points += 1
    if 'license' in spelling_string or 'licence' in spelling_string:
        spelling_points += 1
    return [0, spelling_points, british_spelling_points]

def switchboard_operator_station(spelling, n, test_choice_nmbr): #This function receives the spelling and send it to wherever it should go
    if n == 0:
        return w_0(spelling, test_choice_nmbr)
    if n == 1:
        return w_1(spelling, test_choice_nmbr)
    if n == 2:
        return w_2(spelling, test_choice_nmbr)
    if n == 3:
        return w_3(spelling, test_choice_nmbr)
    if n == 4:
        return w_4(spelling, test_choice_nmbr)
    if n == 5:
        return w_5(spelling, test_choice_nmbr)
    if n == 6:
        return w_6(spelling, test_choice_nmbr)
    if n == 7:
        return w_7(spelling, test_choice_nmbr)
    if n == 8:
        return w_8(spelling, test_choice_nmbr)
    if n == 9:
        return w_9(spelling, test_choice_nmbr)
    if n == 10:
        return w_10(spelling, test_choice_nmbr)
    if n == 11:
        return w_11(spelling, test_choice_nmbr)
    if n == 12:
        return w_12(spelling, test_choice_nmbr)
    if n == 13:
        return w_13(spelling, test_choice_nmbr)
    if n == 14:
        return w_14(spelling, test_choice_nmbr)
    if n == 15:
        return w_15(spelling, test_choice_nmbr)
    if n == 16:
        return w_16(spelling, test_choice_nmbr)
    if n == 17:
        return w_17(spelling, test_choice_nmbr)

print("")
print("Hi there! You will now be given three options for what scores to collect.")
print(" ")
print("If you want to collect French spelling points and spelling accuracy points, answer 0.")
print(" ")
print("If you want to collect French spelling points and British spelling points, answer 1.")
print(" ")
print("If you want to collect spelling accuracy points and accuracy points, but exclude any scores for the words:")
print("")
print("catalogue/catalog")
print("theatre/theater")
print("omelette/omelet")
print(" ")
print("... then you should answer 2.")
print(" ")
print(" ")

test_choice = input("Alright then! What scores do you want to collect?     ")

if test_choice not in ["0","1","2"]:
    raise BaseException("Uh oh! You did not give me an acceptable answer. Try again!") 


for file in os.listdir(directory): #This goes through all the files in the folder
    filename = os.fsdecode(file)
    if filename.endswith(".txt"): #This makes sure the function only looks at txt.files
        newstring = str(r + '/' + filename)
        txt_file = open(newstring)
        spelling_points = 0
        british_spelling_points = 0
        french_spelling_points = 0
        count = 0 #This is to keep track of what spelling we're on
        for spelling in txt_file:
            points = switchboard_operator_station(spelling, count, test_choice)
            #This sends the spelling and the number we're on to the transition function
            #It sends it to its corresponding function, and we get back a list with its three scores.
            fr_pts = points[0]
            french_spelling_points += fr_pts
            sp_pts = points[1]
            spelling_points += sp_pts
            bre_pts = points[2]
            british_spelling_points += bre_pts
            count += 1
            
        
        participant_scores = [spelling_points, british_spelling_points, french_spelling_points]
        list_of_scores.append(participant_scores)
        #This is to collect each respondents scores together in a list.
        #They will make sure that when the results are printed, they will be printed in the same order.
        
        """ Note! If you want to collect the scores for participants within a certain section of scores,
        delete or put a # before the two previous lines and remove the for what you want to do.
        
        These lines target spelling accuracy scores. Just switch the number and/or the >/< symbol. """
        
        #if spelling_points > 11:
            #participant_scores = [spelling_points, british_spelling_points]
            #list_of_scores.append(participant_scores)
        
        """ These lines target British scores."""
            
        #if british_spelling_points > 11:
            #participant_scores = [spelling_points, british_spelling_points]
            #list_of_scores.append(participant_scores)
            
        
            
            

""" Now, the scores can be printed in the same order and be copied into an excel/sheet
    or socscistatistics for further study."""

if test_choice == "2":
    print("Here come the spelling accuracy points:")
    for spelling_scores in list_of_scores:
        print(spelling_scores[0])
    print(" ")
    print("And here come the British spelling points:")
    for british_spelling_scores in list_of_scores:
        print(british_spelling_scores[1])       
else:
    if test_choice in ["1","0"]:
        print("Here come the French spelling points:")
        for french_scores in list_of_scores:
            print(french_scores[2])
        print(" ") 
        if test_choice == "0":
            print("And here come the spelling accuracy points:")
            for spelling_scores in list_of_scores:
                print(spelling_scores[0])
        else:
            print("And here come the British spelling points:")
            for british_spelling_scores in list_of_scores:
                print(british_spelling_scores[1])       
            
            
