#!/usr/bin/env python3
import os
import random

#Clear Screen
def clear_screen():
	if os.name =='nt':
		_ = os.system('cls')
	else:
		_ = os.system('clear')

#Random number generator
def randomNum():
	clear_screen()

	print("Welcome to the random number generator, you can set the range for the number below.\n\n")

#Take user input and convert to integer for random()
	minNum = input("Enter the minimum number you'd like to use: ")
	minNum = int(minNum)
	maxNum = input("Enter the maximum number you'd like to use: ")
	maxNum = int(maxNum)

#Check that input are valid numbers for range
	if minNum > 0 and minNum < maxNum:
		result = random.randrange(minNum, maxNum, 1)
	else:
		clear_screen()
		print("\n\nYou entered an invalid range, minimum number must be > 0 and < maximum number. Please try again!")
		input("Press any button to continue.")
		randomNum()

#Convert integers back into strings for print()
	minNum = str(minNum)
	maxNum = str(maxNum)
	result = str(result)

#Result
	print("\n\n\nRandom number between " + minNum + " and " + maxNum + ": " + result)
	
#Offer user option to run again
	playAgain = input("\n\n\n\n\nWould you like to generate another number?")
	if playAgain == "y" or playAgain == "Y":
		randomNum()
	else:
		clear_screen()
		print("\n\nThanks for using the Random Number Generator!")
		exit()
		return

randomNum()
