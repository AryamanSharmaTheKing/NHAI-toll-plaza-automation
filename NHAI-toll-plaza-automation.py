import tkinter as tk
from tkinter import messagebox
import os



root = tk.Tk()

root.title("NHAI")

heading = tk.Label(root, text="Toll Tax Server", font=("Aerial", 40))
heading.pack(pady=(0,50))

car_type = ""
def on_click_1():
    global car_type
    car_type="HATCHBACK"



def on_click_2():
    global car_type
    car_type="SUV"

def on_click_3():
    global car_type
    car_type="SEDAN"

def on_click_4():
    global car_type
    car_type="SPORTS CAR"

def on_click_5():
    global car_type
    car_type="SUPER CAR"

def on_click_open_gate():
    lb = tk.Label(root, text="GATE OPENED")
    lb.pack()
    if Entry_type_entry.get()=="N":
        tax = 50
        type = "NORMAL"
    elif Entry_type_entry.get()=="GOV":
        type = "GOVERNMENT VEHICLE"
    elif Entry_type_entry.get()=="VIP":
        type = "VIP"
        tax = 30
    with open("Fast_tag_data.txt", "a") as t:
        t.write(f"\nCar Number: {car_no_entry.get()}")
        t.write(f"\nCar Type: {car_type}")
        t.write(f"\nEntry type: {type}")
        if type=="GOVERNMENT VEHICLE":     
            t.write(f"\nTotal Tax: 0")
        else:
            t.write(f"\nTotal Tax: {tax}")
    info = f"""
            CAR NUMBER: {car_no_entry.get()}
            CAR TYPE: {car_type}
            {type}
    """
    messagebox.showinfo(f"TOLL PLAZA", info)
        

frame = tk.Frame(root)
frame.pack()

hatchback = tk.Button(frame, text="HATCHBACK",command=on_click_1)
hatchback.grid(row=1, column=0,padx=15,pady=15)

suv = tk.Button(frame, text="SUV",command=on_click_2)
suv.grid(row=1, column=1,padx=15,pady=15)

sedan = tk.Button(frame, text="SEDAN",command=on_click_3)
sedan.grid(row=1, column=2,padx=15,pady=15)

sports_car = tk.Button(frame, text="SPORTS CAR",command=on_click_4)
sports_car.grid(row=1, column=3,padx=15,pady=15)

super_car = tk.Button(frame, text="SUPER CAR",command=on_click_5)
super_car.grid(row=1, column=4,padx=15,pady=15)

frame = tk.Frame(root)
frame.pack()

car_no_label = tk.Label(frame, text="CAR NUMBER: ")
car_no_label.grid(row=2 ,column=0,padx=5,pady=5)

car_no_entry = tk.Entry(frame)
car_no_entry.grid(row=2,column=1,padx=5,pady=5)


Entry_type_label = tk.Label(frame, text="ENTRY TYPE: ")
Entry_type_label.grid(row=3 ,column=0,padx=5,pady=5)

Entry_type_entry = tk.Entry(frame)
Entry_type_entry.grid(row=3,column=1,padx=5,pady=5)

submit = tk.Button(root, text="OPEN GATE",command=on_click_open_gate)
submit.pack(pady=5)
root.bind('1', lambda event: on_click_1())   
root.bind('2', lambda event: on_click_2())   
root.bind('3', lambda event: on_click_3())         
root.bind('4', lambda event: on_click_4())          
root.bind('5', lambda event: on_click_5()) 

root.bind('<Return>', lambda event: on_click_open_gate()) 

root.mainloop()