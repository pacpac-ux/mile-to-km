from tkinter import *

window = Tk()
window.title('Mile to KM Converter')
window.minsize(height=300, width=500)
window.config(padx=120, pady=90)

def calculate():
    value = float(entry.get())
    result = (value * 1.609)
    number_label.config(text=result)

#Entry
entry = Entry()
entry.grid(row=0, column=1)

#Labels
##Label1 / Mile Label
mile_label = Label(text='Miles', font=('Arial', 10, 'bold'))
mile_label.grid(row=0, column=2)

##Label2 / is equal to label
equal_to_label = Label(text='is equal to', font=('Arial', 10, 'bold'))
equal_to_label.grid(row=1, column=0)

##Label3 / number label
number_label = Label(text='0', font=('Arial', 10, 'bold'))
number_label.grid(row=1, column=1)

##Label4 / km label
km_label = Label(text='km', font=('Arial', 10, 'bold'))
km_label.grid(row=1, column=2)

#Button
submit = Button(text='Calculate', font=('Arial', 10, 'italic'), command=calculate)
submit.grid(row=2, column=1)

window.mainloop()