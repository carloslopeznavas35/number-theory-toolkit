import tkinter as tk

#MISSING: -Only one solution is given when it can have multiple solutions
#         -checkings for a and b (left and mod) being equal
#         -return message if the input arent integers  

def extended_euclidean_algorithm_bezouts_factors_without_checkings(a, b):
    #variables definition
    a=0
    b=0
    d=0
    x=0
    y=1
    z=0
    L=[0]

    #reorganitation of the variables
    if a>b:
        d=b
    else:
        d=a
        a=b

    #euclidean algorithm
    while a%d!=0:
        L.append(a)
        b=a%d
        a=d
        d=b

    #finding the decomposition and bezout's factors
    b=L.pop()
    x=(d-b)/a

    while L[-1]!=0:
        z=x
        x=y
        y=(L[-1]-a)/b
        a=b
        b=L.pop()
        x=x-y*z
        y=z

    x=int(x)
    y=int(y)

    #final descomposition
    return x, y

#function to be exported (without checkings)
#returns x, y such that  gcd(a,b) = (a)*(x) + (b)*(y)   (a and b must be integers greater than 0)
def extended_euclidean_algorithm(a, b):

    #variables definition
    d=0
    x=0
    y=1
    z=0
    L=[0]

    #remember if the first number is the bigger one, to return the factors in the same order
    a_is_bigger = a>b

    #reorganitation of the variables
    if a>b:
        d=b
    else:
        d=a
        a=b

    #if the smaller number divides the bigger one the gcd is the smaller number: d = (d)*(1) + (a)*(0)
    if a%d==0:
        x=1
        y=0

    else:
        #euclides algorithm
        while a%d!=0:
            L.append(a)
            b=a%d
            a=d
            d=b

        #finding the decomposition and bezout's factors
        b=L.pop()
        x=(d-b)//a

        while L[-1]!=0:
            z=x
            x=y
            y=(L[-1]-a)//b
            a=b
            b=L.pop()
            x=x-y*z
            y=z

    #at this point x is the factor of the smaller number and y the factor of the bigger one
    if a_is_bigger:
        return y, x
    else:
        return x, y

def calculate():

    #import the equation the user wants to solve
    left = int(left_entry.get())
    ind = int(ind_entry.get())
    right = int(right_entry.get())
    mod = int(mod_entry.get())

    #simplification of the equation
    right=right-ind
    ind=0
    while right<0:
        right=right+mod
    while right>mod:
        right=right-mod

    gcd_left_mod = euclids_wo_checks.euclidean_algorithm(left, mod)
    if right%gcd_left_mod!=0:
        no_solution_message.config(text='The equation does not have solution.')
        return

    mult_inverse_0, mult_inverse_1=extended_wo_check.extended_euclidean_algorithm_bezouts_factors_without_checkings(left, mod)

    if gcd_left_mod!=1:
        if (mult_inverse_0*left)%mod==1:
            result=mult_inverse_0*right
            return
        elif (mult_inverse_1*left)%mod==1:
            result=mult_inverse_1*right
            return
        else:
            error_message.config(text='Error.')
            return
    else:
        if (mult_inverse_0*left)%mod==1:
            result=mult_inverse_0*right
            multiple_solution_msg.config(text=f'There are {gcd_left_mod} solutions to this equation, this is one of them' )
            return
        elif (mult_inverse_1*left)%mod==1:
            result=mult_inverse_1*right
            multiple_solution_msg.config(text=f'There are {gcd_left_mod} solutions to this equation, this is one of them' )
            return
        else:
            error_message.config(text='Error.')
            return
        
    



    
    

#creates the window
window = tk.Tk()
window.title('Modular equations calculator')
window.geometry('600x500')

#creates widgets
left_entry=tk.Entry(window)
left_entry.grid(row=0, column=0)

ind_entry= tk.Entry(window)
ind_entry.grid(row=0, column=1)

right_entry = tk.Entry(window)
right_entry.grid(row=0, column= 2)

mod_entry = tk.Entry(window)
mod_entry.grid(row=0, column=3)

result = tk.Entry(window)
result.grid(row=1, column=0)

#button to execute the program
calculate_button = tk.Button(
    window,
    text='Calculate',
    command=calculate
)
calculate_button.grid(row=2, column=0)

#no solution message
no_solution_message=tk.Label(window, text='')
no_solution_message.grid(row=3, column=0, columnspan=3)

#error message
error_message=tk.Label(window, text='')
error_message.grid(row=3, column=0, columnspan=3)

#multiple solutions message
multiple_solution_msg=tk.Label(window,text='')
multiple_solution_msg.grid(row=3, column=0, columnspan=3)

#start the program
window.mainloop()
