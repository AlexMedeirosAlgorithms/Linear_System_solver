### CSC6023 - Module 06 - Programming Assignment
### Copyright Alexander Medeiros 2/25/2024

"""
This program is designed to find a maximized solution for a linear system of equations. The user will enter the required parameters including the number of variables 
in the objective function, the coefficients for each variable, and the constraint inequality values and limits. The program will compute both the single variable solutions,
as well as the balanced solutions. A table of the entered values are displayed for the user, the solution of variable values, as well as the best option is displayed for the user.

Methods:
    string_parse(string): - takes the user input string and returns an array of values

    matrix_size(): - defines the size of the matrix

    obj_coeff(): - receives user input for the objective function coefficient values

    input_variable(): - receives user input for the values of the variables in the matrix stating the constraints

    input_inequality(): - receives user input for the inequality limit values

    compute_profits_balanced(size, solutions, coefficients): - arguments are matrix size(integer),solution values for the variables(array),
         and coefficient values (array), computes the objective function using the variable values and coefficients

    find_single_optimal(size, mtx_vals, limit_vals, coefficients): - arguments are matrix size(integer), matrix values(array), 
        values for inequality limits(array), variable coefficients (array),  computes the optimal variable values for the single variable cases

    compute_single_profits(size, coefficients, single_results): - arguments are matrix size(integer), variable coefficients(array), single variable case values(array),
      computes the objective function using the single variable cases and their coefficients

    print_table(size, coefficients, mtx_vals, limit_vals): - arguments are matrix size(integer), matrix values (array), inequality limit values (array), 
        prints table of the matrix values, inequality limits, and coefficient values

    print_single(size, single_results, single_profits): - arguments are matrix size(integer), results from single variable case (array), and profits from single variable cases using coefficients, 
        prints the values to display for a user within a string

    print_balanced(size, solutions, balanced_results):- arguments are matrix size(integer), results from balanced variable case (array), and profits from balanced variable cases using coefficients, 
        prints the values to display for a user within a string

    select_best_option(size, balanced_results, balanced_solutions, single_profits, single_results): - arguments are matrix size(integer), results from single variable case (array), profits from single variable cases using coefficients, 
        results from balanced variable case (array), and profits from balanced variable cases using coefficients. Selects the maximum result of the objective function and returns the value and a boolean to track which scenario was used. 
        
    print_final_selection(size, final_profit, final_results): - arguments are size of the matrix(integer), value of the objective function computed using the most optimal variable values, and the most optimal variable values selected. 
    
    print_dataframe(size, mtx_vals, coefficients, limit_vals): - arguments are matrix size(integer), matrix values (array), inequality limit values (array), 
        prints table of the matrix values, inequality limits, and coefficient values using pandas module
    main():

Usage example found at the bottom of document. 
"""
# Import modules
import numpy as np # used for linear computations and array handling
import pandas as pd # used only for table

# Method to parse through a string and return the values
def string_parse(string): # argument is a string
    test_str = string.replace('[','').replace(']','') # remove brackets
    values = test_str.split(",") # split values
    values = [float(i) for i in values] # store values in a list 
    return values # return the values

# Method to define the number of variables for a linear system
def matrix_size(): 
    dimensions = int(input("How many variables are in the equation?: ")) # user input stores matrix size 
    return dimensions # return the matrix size

# Method to define the coefficient of each variable in the linear system for the objective function
def obj_coeff(): 
    values = input("Enter the coefficient of each variable for the objective function in the form [a,b,c,...]: ") # user inputs the values for the coefficients of the objective function
    output = string_parse(values) # parse the values and obtain list of values
    return output # return the list of values

# Method to receive data for square matrix values stating the constraint
def input_variable():
    test_str = input("Enter the matrix values in the format '[ax,bx,cx,...],[ay,by,cy,...],[az,bz,cz,...],[...]' a,b,c are the rows and x,y,z are the columns of the matrix: ")
    # Store user input string for matrix values, split the values 
    test_str=test_str.replace("[","*[")
    test_str=test_str.replace("]","]*")
    x=test_str.split("*")

    res=[]
    vals= []
    # loop through the split values and store them in lists, using the brackets to determine the start and end of an array
    for i in x:
        if i.startswith("[") and i.endswith("]"):
            i = i.replace('[','').replace(']','')
            #for j in i:
            res.append(i)

    for j in res:
        y=j.split(",")  
        vals.append(y)
    
    # make all the values floats
    vals = [[float(j) for j in i] for i in vals]

    return vals # return the list of values

# Method to receive constraint limit values
def input_inequality():
    string = input('Enter the values for the inequality constraints in the format [a,b,c...]: ') # user input for the inequality constraints
    output = string_parse(string)
    return output # return the list of constraint values

# Method to compute the balanced objective function 
def compute_profits_balanced(size, solutions, coefficients):
    result=0 # variable to store the total accumulate profit
    for index in range(size):
        result += solutions[index]*coefficients[index] # multiple the coefficient with the value for the variable, and accumulate the value
    return result # return the total value
       
# Method to find the optimum value for each single variable
def find_single_optimal(size, mtx_vals, limit_vals, coefficients):

    list = [] # list to store items
    all_items = [] # list to store all items

    for i in range(size): # loop through matrix values, store into a list along with name of which variable they belong to
        list=[f'Variable {i+1}']
        for k in range(size):
            list.append((mtx_vals[k][i]))
            
        list.append(coefficients[i])
        all_items.append(list)
        
    np.array(mtx_vals) # make a numpy array with the matrix values
    mtx_vals_t = np.transpose(mtx_vals) # transpose the values

    base = [] # empty list
    list = [] # empty list
   
    for i in range(size): # loop through the permutations of matrix values
        for j in range(size):
            if all_items[i][j+1] !=0:
                list.append(limit_vals[j]/all_items[i][j+1]) # compute limit constraint divided by matrix value
            else:
                list.append(0) #handle division by zero case from divisions
        base.append(list) # store the value of each quotient
        list = []  # empty the list
    
    optimal = 0 # optimal tracker
    individual_optimums = [] # list to store optimum values

    for j in range(size): # for element in matrix

        for element in base[j]: # for element in list of quotient values

            limit_value = limit_vals[j] # store the associated constraint limit value of the loop

            for i in range(size): # for element in matrix

                product = mtx_vals_t[j][i]*element # compute the product of the matrix value and the element in the matrix

                #items = mtx_vals_t[j][i],element,product, limit_value ## for debugging
            
                if product != 0: # if condition to find the optimal element, exclude 0 values
                    if product < limit_value: # if the product is within the limit constraint
                        if optimal*mtx_vals_t[j][i] < limit_value: # if the product of the optimal element is greater than the current loop product value value
                            optimal=element # make the optimal value the current loop element and track the optimal element
                            
                #print(items) ## for debugging

        individual_optimums.append([optimal,int(j+1)]) # store the optimal value for the loop and the loop index associated with the variable
        optimal=0 # reset the optimum

    return individual_optimums # return the optimum values

# Method to compute the profits for the single variable results
def compute_single_profits(size, coefficients, single_results):
    
    single_profits = [] # list to store profit values
    for i in range(size): # loop through list of results
        profits = single_results[i][0]*coefficients[i] # compute the product of the result*coefficient for the associated variable
        single_profits.append([profits,single_results[i][1]]) # append the item to the list
    return single_profits # return the list of values

# Method to print a table without using modules
def print_table(size,coefficients,mtx_vals,limit_vals):

    list = []
    all_items = []

    for i in range(size):
        list=[f'Variable {i+1}']
        for k in range(size):
            list.append((mtx_vals[k][i]))
            
        list.append(coefficients[i])
        all_items.append(list)

    string = ['SUPPLY']
    for index in range(size): string.append(f'CONSTRAINT {index}, ')
    string.append('PROFIT')
    print(string)
    for index in range(size): print(f'{all_items[index]}')
    string = ['AVAILABILITY, ']
    for index in range(size): string.append(limit_vals[index])
    print(string)

# Method to print the single variable results and profits
def print_single(size, single_results, single_profits):
    output_string_single = "The profit for the single results are:\n" # begin a string
    for i in range(size): # loop through items in results, profits and combine values into the string
        output_string_single += f' for a quantity of {single_results[i][0]} using only variable {single_results[i][1]}, the profit is ${single_profits[i][0]}\n'
    print(output_string_single) # print the final string

# Method to print the balanced solution variable values and profits
def print_balanced(size, solutions, balanced_results):
    output_string_balanced = "The profit for the balanced results are:\n" # begin a string
    for i in range(size): # loop through items in solutions
        output_string_balanced += f' for a quantity {solutions[i]} of variable {i+1},\n' # combine items to the string 

    output_string_balanced+=f' the profit is ${balanced_results}' # add profit sentence to the string
    print(output_string_balanced) # print the string

# Method to select the best result between balanced and single variable results
def select_best_option(size, balanced_results, balanced_solutions, single_profits, single_results):
    max_profit,max_result = 0,0 # track a local max profit, values for the variables
    best_profit,best_result = 0,0 # track the global optimal profit, value for the variables
    boolean = 0 # track which result was used, True for balanced, False for single. This is used when printing the selections
    for i in range(size): # loop trough items in the results

        if single_profits[i][0] > max_profit: # if the profit item of the current loop is greater than the tracked max profit
            max_profit,max_result = single_profits[i][0],[single_results[i][0],single_profits[i][1]] # store the profit item and variable value as the max

    if max_profit < balanced_results: # if the local max value for the single results profit is less than the balanced result profit
    
        best_profit,best_result,boolean = balanced_results, balanced_solutions, True # make the global optimal profit and variable value the balanced results
    else:
        best_profit,best_result,boolean =max_profit,max_result, False # otherwise make the global optimal the single profit and variable value 
   
    return best_profit,best_result,boolean # return the optimal profit and variable value

# Method to print the final selections
def print_final_selection(size,final_profit,final_results,boolean):

    final_string = f'The best option and final selection is ${final_profit},'
    
    if boolean == True : # When balanced option was used Boolean is true, print this statement
        for i in range(len(final_results)):
            final_string += f' using a quantity of {final_results[i]} for variable {i+1}'
    else: # when single option was used Boolean is false, print this statement
        final_string += f' using a quantity of {final_results[0]} for variable {final_results[1]}'
    print(final_string)

# Method to print a table using pandas dataframes
def print_dataframe(size, mtx_vals,coefficients,limit_vals):
    mtx_vals = np.array(mtx_vals) # put matrix values into numpy aray

    mtx_vals_t = np.transpose(mtx_vals) # transpose the matrix

    coefficients = np.array(coefficients) # numpy array coefficients

    limit_vals=np.array(limit_vals)  # numpy array constraint values

    limit_vals = limit_vals.reshape(-1,len(limit_vals)) # reshape the array to be columns instead of a row

    names = []
    constraints = []

    for i in range(size): # create names for table rows and columns
        names.append(f'Variable {i+1}:')
        constraints.append(f'Constraint {i+1}')

    names = np.array(names) # make the names into a numpy array

    df1 = pd.DataFrame(mtx_vals_t,columns = constraints) # construct the dataframe

    df_limit = pd.DataFrame(limit_vals, columns=constraints) # dataframe of limit values

    df2 = pd.DataFrame(names) # dataframe of names

    df2 = df1.insert(0,'Supply',names, False) # insert column of names into dataframe

    df3 = pd.DataFrame(coefficients) # dataframe of coefficients

    df5 = df1.insert(size+1,'Profit',coefficients,False) # insert the coefficient values into dataframe

    df6 = pd.DataFrame(np.reshape(limit_vals,(-1,len(limit_vals)))) # reshape the limit vals array

    df = df1.append(df_limit, ignore_index=True) # insert the limit values into the dataframe

    df.loc[size, 'Supply'] = 'Available' # insert text label into dataframe

    print(df.to_string(index=False, header=True)) # print the dataframe in the terminal

# Main method 
def main():

    # user inputs
    try: # handle exceptions for user inputs
        
        size = matrix_size() # user input matrix size

        coefficients = obj_coeff() # user input coefficients for variables using the form [#x,#y,#z]

        mtx_vals = input_variable() # user input for matrix values for variables, using the form '[ax,bx,cx,...],[ay,by,cy,...],[az,bz,cz,...],[...]' a,b,c are the rows and x,y,z are the columns of the matrix

        limit_vals = input_inequality() # user input for inequality limits, in the form [#a,#b,#c]
        
    except: # when user input is invalid restart the program
        print('User entry was invalid, try again')
        main()

    # linear equations solvers
    try: # handle exceptions for incorrect or missing values
        
        A = np.array(mtx_vals) # create numpy array with matrix values

        inv_A = np.linalg.inv(A) 

        b = np.array(limit_vals) # create numpy array with the inequality constraint limit values

        balanced_solutions = np.linalg.inv(A).dot(b) # compute the balanced solutions for the system variables

    except: # when user input is invalid restart the program
        print('User entry was invalid, try again')
        main()
    
    # final results    
    balanced_results = compute_profits_balanced(size, balanced_solutions, coefficients) # compute the balance solution variable values and profits

    single_results = find_single_optimal(size, mtx_vals, limit_vals, coefficients)   # compute the single variable values             

    single_profits = compute_single_profits(size, coefficients, single_results) # compute the single variable profits 

    final_profit,final_results,boolean = select_best_option(size, balanced_results, balanced_solutions, single_profits, single_results) # select the best result between single and balanced solutions

    # print statements

    # print_table(size,coefficients,mtx_vals,limit_vals) # table without using modules

    print_dataframe(size, mtx_vals,coefficients,limit_vals) # table using pandas

    print_single(size, single_results,single_profits) # print the single profits and variable values

    print_balanced(size, balanced_solutions, balanced_results) # print the balanced solution profits and variable values

    print_final_selection(size,final_profit,final_results,boolean) # print the optimal solution
 
if __name__=="__main__":
    main()
    
###### EXAMPLE USAGE 1 - Pants/Jackets Example ######
    
# Python 3.7.12 | packaged by conda-forge | (default, Oct 26 2021, 05:35:01) [MSC v.1916 64 bit (AMD64)] on win32
# Type "help", "copyright", "credits" or "license()" for more information.
# >>> 
# == RESTART: C:\Users\User\Desktop\code\CSC6023\Class06\AMedeirosModule06PA.py ==
# How many variables are in the equation?: 2
# Enter the coefficient of each variable for the objective function in the form [a,b,c,...]: [50,40]
# Enter the matrix values in the format '[ax,bx,cx,...],[ay,by,cy,...],[az,bz,cz,...],[...]' a,b,c are the rows and x,y,z are the columns of the matrix: [1,1.5],[2,1]
# Enter the values for the inequality constraints in the format [a,b,c...]: [750,1000]
#      Supply  Constraint 1  Constraint 2  Profit
# Variable 1:           1.0           2.0    50.0
# Variable 2:           1.5           1.0    40.0
#   Available         750.0        1000.0     NaN
# The profit for the single results are:
#  for a quantity of 500.0 using only variable 1, the profit is $25000.0
#  for a quantity of 500.0 using only variable 2, the profit is $20000.0

# The profit for the balanced results are:
#  for a quantity 375.0 of variable 1,
#  for a quantity 250.0 of variable 2,
#  the profit is $28750.0
# The best option and final selection is $28750.0, using a quantity of 375.0 for variable 1 using a quantity of 250.0 for variable 2
# >>> 
    
###### EXAMPLE USAGE 2 - Chemicals Example ######
    
# == RESTART: C:\Users\User\Desktop\code\CSC6023\Class06\AMedeirosModule06PA.py ==
# How many variables are in the equation?: 3
# Enter the coefficient of each variable for the objective function in the form [a,b,c,...]: [3000,2000,2000]
# Enter the matrix values in the format '[ax,bx,cx,...],[ay,by,cy,...],[az,bz,cz,...],[...]' a,b,c are the rows and x,y,z are the columns of the matrix: [2,4,5],[1,2,4],[8,0,3]
# Enter the values for the inequality constraints in the format [a,b,c...]: [300,200,300]
#      Supply  Constraint 1  Constraint 2  Constraint 3  Profit
# Variable 1:           2.0           1.0           8.0  3000.0
# Variable 2:           4.0           2.0           0.0  2000.0
# Variable 3:           5.0           4.0           3.0  2000.0
#   Available         300.0         200.0         300.0     NaN
# The profit for the single results are:
#  for a quantity of 37.5 using only variable 1, the profit is $112500.0
#  for a quantity of 75.0 using only variable 2, the profit is $150000.0
#  for a quantity of 50.0 using only variable 3, the profit is $100000.0

# The profit for the balanced results are:
#  for a quantity 25.0 of variable 1,
#  for a quantity 20.833333333333343 of variable 2,
#  for a quantity 33.333333333333314 of variable 3,
#  the profit is $183333.3333333333
# The best option and final selection is $183333.3333333333, using a quantity of 25.0 for variable 1 using a quantity of 20.833333333333343 for variable 2 using a quantity of 33.333333333333314 for variable 3
# >>> 