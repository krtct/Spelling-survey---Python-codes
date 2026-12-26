#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Nov 16 15:47:02 2026

@author: kurtk
"""


""" Hello! This function is for collecting spelling accuracy scores and American scores."""

import os

list_of_scores = []

reply = input("Hello there! Please paste the directory link to the folder the files are in, no bracket at the end: ")

r = str(reply)

directory = os.fsencode(r)

""" These below functions are designed for each tested spelling in the study.
    It rewards each spellings with two scores: one point for being British,
    and one point for being accurately spelled. """

def w_0(spelling):
    spelling_string = str(spelling)
    spelling_pts = 0
    american_pts = 0
    if 'amateur' in spelling_string:
        spelling_pts += 1
    return [spelling_pts, american_pts]


def w_1(spelling):
    spelling_string = str(spelling)
    spelling_pts = 0
    american_pts = 0
    if 'l' in spelling_string:
        if 'll' not in spelling_string:
            if 'x' not in spelling_string:
                american_pts += 1
    if 'cancelled' in spelling_string or 'canceled' in spelling_string:
        spelling_pts += 1
    return [spelling_pts, american_pts]
    
    
def w_2(spelling):
    spelling_string = str(spelling)
    spelling_pts = 0
    american_pts = 0
    if 'bor' in spelling_string:
        american_pts += 1
    if 'neighbour' in spelling_string or 'neighbor' in spelling_string:
        spelling_pts += 1
    return [spelling_pts, american_pts]

    
def w_3(spelling):
    spelling_string = str(spelling)
    spelling_pts = 0
    american_pts = 0
    if 'z' in spelling_string:
        american_pts += 1
    if 'organization' in spelling_string or 'organisation' in spelling_string:
        spelling_pts += 1
    return [spelling_pts, american_pts]
    
def w_4(spelling):
    spelling_string = str(spelling)
    spelling_pts = 0
    american_pts = 0
    if 'ue' not in spelling_string:
        if 'ge' not in spelling_string:
            if 'g' in spelling_string:
                if 'gh' not in spelling_string:
                    american_pts += 1
    if 'catalog' in spelling_string or 'catalogue' in spelling_string:
        if 'cataloge' in spelling_string:
            spelling_pts += 0
        else:
            spelling_pts += 1
    return [spelling_pts, american_pts]
    
def w_5(spelling):
    spelling_string = str(spelling)
    spelling_pts = 0
    american_pts = 0
    if 'pa' in spelling_string:
        american_pts += 1
    if 'pyjamas' in spelling_string or 'pajamas' in spelling_string:
        spelling_pts += 1
    return [spelling_pts, american_pts]
    

def w_6(spelling):
    spelling_string = str(spelling)
    spelling_pts = 0
    american_pts = 0
    if 'mol' in spelling_string:
        american_pts += 1
    if 'moulding' in spelling_string or 'molding' in spelling_string:
        spelling_pts += 1
    return [spelling_pts, american_pts]
   
def w_7(spelling):
    spelling_string = str(spelling)
    spelling_pts = 0
    american_pts = 0
    if 'surveillance' in spelling_string:
        spelling_pts += 1
    return [spelling_pts, american_pts]

def w_8(spelling):
    spelling_string = str(spelling)
    spelling_pts = 0
    american_pts = 0
    if 'z' in spelling_string:
        american_pts += 1
    if 'cozy' in spelling_string or 'cosy' in spelling_string:
        spelling_pts += 1
    return [spelling_pts, american_pts]

def w_9(spelling):
    spelling_string = str(spelling)
    spelling_pts = 0
    american_pts = 0
    if 'er' in spelling_string:
        if 'ere' not in spelling_string:
            american_pts += 1
    if 'theatre' in spelling_string or 'theater' in spelling_string:
        spelling_pts += 1
    return [spelling_pts, american_pts]
    
def w_10(spelling):
    spelling_string = str(spelling)
    spelling_pts = 0
    american_pts = 0
    if 'aluminium' in spelling_string or 'aluminum' in spelling_string:
        spelling_pts += 1
    return [spelling_pts, american_pts]

def w_11(spelling):
    spelling_string = str(spelling)
    spelling_pts = 0
    american_pts = 0
    if 'll' not in spelling_string:
        american_pts += 1
    if 'traveller' in spelling_string or 'traveler' in spelling_string:
        spelling_pts += 1
    return [spelling_pts, american_pts]
    
def w_12(spelling):
    spelling_string = str(spelling)
    spelling_pts = 0
    american_pts = 0
    if 'gray' in spelling_string:
        american_pts += 1
    if 'grey' in spelling_string or 'gray' in spelling_string:
        spelling_pts += 1
    return [spelling_pts, american_pts]

def w_13(spelling):
    spelling_string = str(spelling)
    spelling_pts = 0
    american_pts = 0
    if 'zi' in spelling_string or 'zei' in spelling_string:
        american_pts += 1
    if 'analysing' in spelling_string or 'analyzing' in spelling_string:
        spelling_pts += 1
    return [spelling_pts, american_pts]

def w_14(spelling):
    spelling_string = str(spelling)
    spelling_pts = 0
    american_pts = 0
    if 'or' in spelling_string:
        american_pts += 1
    if 'behaviour' in spelling_string or 'behavior' in spelling_string:
        spelling_pts += 1
    return [spelling_pts, american_pts]

def w_15(spelling):
    spelling_string = str(spelling)
    spelling_pts = 0
    american_pts = 0
    if 'let' in spelling_string:
        if 'lete' not in spelling_string:
            if 'lett' not in spelling_string:
                american_pts += 1
    if 'omelette' in spelling_string:
        spelling_pts += 1
    else:
        if 'omelet' in spelling_string:
            if 'omelett' not in spelling_string:
                spelling_pts += 1
    return [spelling_pts, american_pts]
        

def w_16(spelling):
    spelling_string = str(spelling)
    spelling_pts = 0
    american_pts = 0
    if 'marriage' in spelling_string:
        spelling_pts += 1
    return [spelling_pts, american_pts]
    
def w_17(spelling):
    spelling_string = str(spelling)
    spelling_pts = 0
    american_pts = 0
    if 'nse' in spelling_string or 'licens' in spelling_string:
        american_pts += 1
    if 'license' in spelling_string or 'licence' in spelling_string:
        spelling_pts += 1
    return [spelling_pts, american_pts]

def switchboard_operator_station(spelling, n): #This function receives the spelling and send it to wherever it should go
    if n == 0:
        return w_0(spelling)
    if n == 1:
        return w_1(spelling)
    if n == 2:
        return w_2(spelling)
    if n == 3:
        return w_3(spelling)
    if n == 4:
        return w_4(spelling)
    if n == 5:
        return w_5(spelling)
    if n == 6:
        return w_6(spelling)
    if n == 7:
        return w_7(spelling)
    if n == 8:
        return w_8(spelling)
    if n == 9:
        return w_9(spelling)
    if n == 10:
        return w_10(spelling)
    if n == 11:
        return w_11(spelling)
    if n == 12:
        return w_12(spelling)
    if n == 13:
        return w_13(spelling)
    if n == 14:
        return w_14(spelling)
    if n == 15:
        return w_15(spelling)
    if n == 16:
        return w_16(spelling)
    if n == 17:
        return w_17(spelling)
    

for file in os.listdir(directory): #This goes through all the files in the folder
    filename = os.fsdecode(file)
    if filename.endswith(".txt"): #This makes sure the function only looks at txt.files
        newstring = str(r + '/' + filename)
        txt_file = open(newstring)
        spelling_points = 0
        american_spelling_points = 0
        count = 0 #This is to keep track of what spelling we're on
        for spelling in txt_file:
            points = switchboard_operator_station(spelling, count)
            #This sends the spelling and the number we're on to the transition function
            #It sends it to its corresponding function, and we get back a list with its two scores.
            sp_pts = points[0]
            spelling_points += sp_pts
            ame_pts = points[1]
            american_spelling_points += ame_pts
            count += 1
            
        
        participant_scores = [spelling_points, american_spelling_points]
        list_of_scores.append(participant_scores)
        #This is to collect each respondents scores together in a list.
        #They will make sure that when the results are printed, they will be printed in the same order.
        
        """ Note! If you want to collect the scores for participants within a certain section of scores,
        delete or put a # before the two previous lines and remove the for what you want to do.
        
        These lines target spelling accuracy scores. Just switch the number and/or the >/< symbol. """
        
        #if spelling_points > 11:
            #participant_scores = [spelling_points, american_spelling_points]
            #list_of_scores.append(participant_scores)
        
        """ These lines target American scores."""
            
        #if american_spelling_points > 11:
            #participant_scores = [spelling_points, american_spelling_points]
            #list_of_scores.append(participant_scores)
            
        
            
            

""" Now, the scores can be printed in the same order and be copied into an excel/sheet
    or socscistatistics for further study."""

print("Here come the spelling accuracy points:")

for spelling_scores in list_of_scores:
    print(spelling_scores[0])
    
print("")

print("Here come the American spelling points:")
for american_spelling_scores in list_of_scores:
    print(american_spelling_scores[1])           
            
      
            