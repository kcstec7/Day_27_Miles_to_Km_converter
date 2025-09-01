# Exercise for Day 27: A converter from Miles into Kilometers

import tkinter

def miles_to_kilometers():
    try:
        miles = float(user_input.get())
    except ValueError:
        miles = 0
    kilometers = miles * 1.60934
    result_label.config(text=f"{kilometers}")

window = tkinter.Tk()
window.title("Mile to Km Converter")
window.minsize(width=285, height=100)
window.config(padx=50, pady=50) # It's like a border around the window

# Start window at the center of the screen
window.eval('tk::PlaceWindow . center')

user_input = tkinter.Entry(width=10, justify="center")
user_input.grid(column=1, row=1)
user_input.focus()

miles_label = tkinter.Label(text="Miles")
miles_label.grid(column=2, row=1)

is_equal_label = tkinter.Label(text="is equal to")
is_equal_label.grid(column=0, row=2)

result_label = tkinter.Label(text="0")
result_label.grid(column=1, row=2)

km_label = tkinter.Label(text="Km")
km_label.grid(column=2, row=2)

convertion_button = tkinter.Button(text="Calculate", command=miles_to_kilometers)
convertion_button.grid(column=1, row=3)

window.mainloop()