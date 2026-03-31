#gui first test
import tkinter as tk
import core_computing as cc

root = tk.Tk()
root.title("Signature Checker")
root.geometry("300x120")
root.attributes("-topmost", True)
name_var=tk.StringVar()
string_var = tk.StringVar()

def calculate_buffer(event):
    calculate()

def calculate():
    string_var.set("Calculating")
    result = cc.check_signature(name_var.get())
    string_var.set(result)
    

sig_input_label = tk.Label(root, text="Enter signature of rock")
name_entry = tk.Entry(root,textvariable = name_var, font=('calibre',10,'normal'))

stop_button = tk.Button(root, text="Stop", width=25, command=root.destroy)
calculate_button = tk.Button(root, text="Calculate", width=25, command=calculate)
result_label = tk.Label(root, textvariable=string_var)
root.bind('<Return>', calculate_buffer)

sig_input_label.pack(anchor = tk.N)
name_entry.pack(anchor = tk.N)
result_label.pack()
stop_button.pack(side = tk.BOTTOM, fill = tk.X)
calculate_button.pack(side = tk.BOTTOM, fill = tk.X)

root.mainloop()
