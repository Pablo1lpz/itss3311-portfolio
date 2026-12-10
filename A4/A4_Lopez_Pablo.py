# FILE HEADER
# =========================================================
# ITSS 3311 - Assignment 4: Student Grade Book Lookup
# Student Name: Pablo Lopez
# Date: September 20, 2026
# File: A4_Lopez_Pablo.py
#
# Description:
# Looks up a student in a grade book dictionary. If found
# gives stats. If not found asks to add the student.
# Uses: dictionaries, lists, sum(), len(), max(), sorted()
# =========================================================

# Step 1: Set Up the Grade Book
# TODO: Create a dictionary with at least 3 students.
# Each value should be a list of at least 3 quiz scores.
gradebook = {
    "Maria": [88, 92, 79],
    "John": [75, 80, 85],
    "Sarah": [95, 90, 98]
}

# Step 2: Ask for a Name and Check the Dictionary
name = input("Enter a student's name: ")

if name in gradebook:
    scores = gradebook[name]
    
    # Step 3: If the Student Is Found
    
    # TODO: Compute the average using sum() and len()
    average = sum(scores) / len(scores)
    
    # TODO: Compute the highest score using max()
    highest = max(scores)
    
    # TODO: Count how many scores are strictly above the average.
    above_count = 0
    for s in scores:
        if s > average:
            above_count = above_count + 1
            
    sorted_scores = sorted(scores, reverse=True)
    
    # TODO: Print the full report — name, scores, average, highest,
    # above-average count, and the sorted list. Label everything clearly.
    print(name + ":", scores)
    print("Average:", round(average, 2))
    print("Highest:", highest)
    print("Scores above average:", above_count)
    print("Sorted (highest to lowest):", sorted_scores)

else:
    # Step 4: If the Student Is NOT Found
    
    # TODO: Tell the user the name wasn't found
    print(name, "is not in the grade book.")
    
    # TODO: Ask if they'd like to add this student (Y/N)
    choice = input("Would you like to add " + name + "? Enter Y or N: ")
    
    if choice.upper() == "Y":
        # TODO: ask for scores as one comma-separated line
        raw_scores = input("Enter " + name + "'s scores, separated by commas: ")
        
        
        # The trickiest part for me was remembering that split() makes a list 
        # of strings tjat I have to use a loop to convert them all into integers
        # before I can actually do any math with them later
        pieces = raw_scores.split(",")
        scores = []
        for p in pieces:
            scores.append(int(p))
            
        # TODO: add the new student to gradebook
        gradebook[name] = scores
        print(name, "added!")
        
        # TODO: now run the SAME report logic from Step 3 on this student
        average = sum(scores) / len(scores)
        highest = max(scores)
        
        above_count = 0
        for s in scores:
            if s > average:
                above_count = above_count + 1
                
        sorted_scores = sorted(scores, reverse=True)
        
        print(name + ":", scores)
        print("Average:", round(average, 2))
        print("Highest:", highest)
        print("Scores above average:", above_count)
        print("Sorted (highest to lowest):", sorted_scores)