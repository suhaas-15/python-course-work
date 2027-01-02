# Importing required modules
# immport module syntax: import module_name

# importing module 
import addition 

# importing function from module
# syntax: from module_name impoet func_name
from subtraction import sub 

import multiplication 
from division import div

# main block 
if __name__=="__main__":
    # main code 
    print("welcome to small calculator")
    print("select operation: \n 1.addition \n 2.Multiplication \n 3.subtraction \n 4.division \n 5.Exit")
    choice = int (input("enter your operation:"))

    