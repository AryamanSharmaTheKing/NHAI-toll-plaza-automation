import tkinter as tk
from tkinter import messagebox
import os

root = tk.Tk()
root.title("NHAI")
root.geometry("560x580")
root.configure(bg="#11111B")

car_type = ""

def on_click_1():
    global car_type
    car_type = "HATCHBACK"
    update_selection_visuals()

def on_click_2():
    global car_type
    car_type = "SUV"
    update_selection_visuals()

def on_click_3():
    global car_type
    car_type = "SEDAN"
    update_selection_visuals()

def on_click_4():
    global car_type
    car_type = "SPORTS CAR"
    update_selection_visuals()

def on_click_5():
    global car_type
    car_type = "SUPER CAR"
    update_selection_visuals()

def update_selection_visuals():
    btns = [hatchback, suv, sedan, sports_car, super_car]
    types = ["HATCHBACK", "SUV", "SEDAN", "SPORTS CAR", "SUPER CAR"]
    for btn, t in zip(btns, types):
        if car_type == t:
            btn.config(bg="#89B4FA", fg="#11111B")
        else:
            btn.config(bg="#313244", fg="#CDD6F4")

def on_click_open_gate():
    lb = tk.Label(card_inner, text="GATE OPENED", font=("Helvetica", 10, "bold"), fg="#A6E3A1", bg="#1E1E2E")
    lb.pack(pady=5)
    if Entry_type_entry.get() == "N":
        tax = 50
        type = "NORMAL"
    elif Entry_type_entry.get() == "GOV":
        type = "GOVERNMENT VEHICLE"
    elif Entry_type_entry.get() == "VIP":
        type = "VIP"
        tax = 30
    with open("Fast_tag_data.txt", "a") as t:
        t.write(f"\nCar Number: {car_no_entry.get()}")
        t.write(f"\nCar Type: {car_type}")
        t.write(f"\nEntry type: {type}")
        if type == "GOVERNMENT VEHICLE":     
            t.write(f"\nTotal Tax: 0")
        else:
            t.write(f"\nTotal Tax: {tax}")
    info = f"""
            CAR NUMBER: {car_no_entry.get()}
            CAR TYPE: {car_type}
            {type}
    """
    messagebox.showinfo(f"TOLL PLAZA", info)

main_container = tk.Frame(root, bg="#11111B")
main_container.pack(fill="both", expand=True, padx=25, pady=20)

heading = tk.Label(main_container, text="🛣️ Toll Tax Server", font=("Helvetica", 20, "bold"), fg="#89B4FA", bg="#11111B")
heading.pack(anchor="w", pady=(0, 15))

card_frame = tk.Frame(main_container, bg="#1E1E2E", bd=0, relief="flat")
card_frame.pack(fill="x", pady=5)

card_inner = tk.Frame(card_frame, bg="#1E1E2E")
card_inner.pack(fill="x", padx=18, pady=18)

type_label = tk.Label(card_inner, text="SELECT VEHICLE TYPE:", font=("Helvetica", 10, "bold"), fg="#CDD6F4", bg="#1E1E2E")
type_label.pack(anchor="w", pady=(0, 10))

btn_frame = tk.Frame(card_inner, bg="#1E1E2E")
btn_frame.pack(fill="x", pady=5)

hatchback = tk.Button(btn_frame, text="HATCHBACK - 1", font=("Helvetica", 9, "bold"), bg="#313244", fg="#CDD6F4", activebackground="#B4BEFE", activeforeground="#11111B", relief="flat", padx=8, pady=6, cursor="hand2", command=on_click_1)
hatchback.grid(row=0, column=0, padx=4, pady=4)

suv = tk.Button(btn_frame, text="SUV - 2", font=("Helvetica", 9, "bold"), bg="#313244", fg="#CDD6F4", activebackground="#B4BEFE", activeforeground="#11111B", relief="flat", padx=8, pady=6, cursor="hand2", command=on_click_2)
suv.grid(row=0, column=1, padx=4, pady=4)

sedan = tk.Button(btn_frame, text="SEDAN - 3", font=("Helvetica", 9, "bold"), bg="#313244", fg="#CDD6F4", activebackground="#B4BEFE", activeforeground="#11111B", relief="flat", padx=8, pady=6, cursor="hand2", command=on_click_3)
sedan.grid(row=0, column=2, padx=4, pady=4)

sports_car = tk.Button(btn_frame, text="SPORTS - 4", font=("Helvetica", 9, "bold"), bg="#313244", fg="#CDD6F4", activebackground="#B4BEFE", activeforeground="#11111B", relief="flat", padx=8, pady=6, cursor="hand2", command=on_click_4)
sports_car.grid(row=0, column=3, padx=4, pady=4)

super_car = tk.Button(btn_frame, text="SUPER CAR- 5", font=("Helvetica", 9, "bold"), bg="#313244", fg="#CDD6F4", activebackground="#B4BEFE", activeforeground="#11111B", relief="flat", padx=8, pady=6, cursor="hand2", command=on_click_5)
super_car.grid(row=0, column=4, padx=4, pady=4)

form_frame = tk.Frame(card_inner, bg="#1E1E2E")
form_frame.pack(fill="x", pady=(15, 5))

car_no_label = tk.Label(form_frame, text="CAR NUMBER:", font=("Helvetica", 10, "bold"), fg="#CDD6F4", bg="#1E1E2E")
car_no_label.grid(row=0, column=0, sticky="w", pady=8, padx=(0, 10))

car_no_entry = tk.Entry(form_frame, font=("Helvetica", 11), bg="#313244", fg="#FFFFFF", insertbackground="white", relief="flat", highlightbackground="#45475a", highlightcolor="#89B4FA", highlightthickness=1)
car_no_entry.grid(row=0, column=1, sticky="ew", pady=8, ipady=4)

Entry_type_label = tk.Label(form_frame, text="ENTRY TYPE:", font=("Helvetica", 10, "bold"), fg="#CDD6F4", bg="#1E1E2E")
Entry_type_label.grid(row=1, column=0, sticky="w", pady=8, padx=(0, 10))

Entry_type_entry = tk.Entry(form_frame, font=("Helvetica", 11), bg="#313244", fg="#FFFFFF", insertbackground="white", relief="flat", highlightbackground="#45475a", highlightcolor="#89B4FA", highlightthickness=1)
Entry_type_entry.grid(row=1, column=1, sticky="ew", pady=8, ipady=4)

form_frame.grid_columnconfigure(1, weight=1)

submit = tk.Button(main_container, text="OPEN GATE", font=("Helvetica", 11, "bold"), bg="#89B4FA", fg="#11111B", activebackground="#B4BEFE", activeforeground="#11111B", relief="flat", pady=10, cursor="hand2", command=on_click_open_gate)
submit.pack(fill="x", pady=(15, 5))

submit.bind("<Enter>", lambda e: submit.config(bg="#B4BEFE"))
submit.bind("<Leave>", lambda e: submit.config(bg="#89B4FA"))

root.bind('1', lambda event: on_click_1())    
root.bind('2', lambda event: on_click_2())    
root.bind('3', lambda event: on_click_3())         
root.bind('4', lambda event: on_click_4())          
root.bind('5', lambda event: on_click_5()) 
root.bind('<Return>', lambda event: on_click_open_gate()) 

root.mainloop()
