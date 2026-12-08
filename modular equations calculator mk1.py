import tkinter as tk
import extended_euclides_algorithm_bezouts_factors_without_checkings as extended_wo_check
import euclides_algorithm_function as euclids_wo_checks

#MISSING: -Only one solution is given when it can have multiple solutions
#         -checkings for a and b (left and mod) being equal
#         -return message if the input arent integers  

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

    gcd_left_mod = euclids_wo_checks.euclides_algorithm(left, mod)
    if right%gcd_left_mod!=0:
        no_solution_message.config(text='The equation does not have solution.')
        return

    mult_inverse_0, mult_inverse_1=extended_wo_check.extended_euclides_algorithm_bezouts_factors_without_checkings(left, mod)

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