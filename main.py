#main.py

#imports
import customtkinter as ct #for gui
import subprocess #for opening the solver and genrator fills when the button is clicked

ct.set_appearance_mode("system") #setting the dark/light mode to system default

win = ct.CTk()#creating customtkinter window
win.title("Sudoku App") #setting window title

#window dimensions
WIN_WIDTH = 600
WIN_HEIGHT = 300
win.geometry(f"{WIN_WIDTH}x{WIN_HEIGHT}")

def play(): #called when play_btn is pressed
    win.destroy() #shuts the main window
    subprocess.Popen(["python", "genarator.py"]) #runs generator.py without any issues

def solve(): #called when solve_btn is clicked
    win.destroy() #shuts current window
    subprocess.Popen(["python", "solver.py"]) #opens solver.pr

#play button GUI formatting and placing
play_btn = ct.CTkButton(win, text='Play', text_color=("black", "white"), font=("times new roman", 30), width=250, height=150, command=play, corner_radius=10)
play_btn.grid(column=0, row=0, padx=20, pady=20, sticky="nsew")

#solve button GUI formatting and placing
solve_btn = ct.CTkButton(win, text='Solver', text_color=("black", "white"), font=("times new roman", 30), width=250, height=150, command=solve, corner_radius=10)
solve_btn.grid(column=1, row=0, padx=20, pady=20, sticky="nsew")

#setting colunms to have same weight (equal width)
win.grid_columnconfigure(0, weight=1)
win.grid_columnconfigure(1, weight=1)
win.grid_rowconfigure(0, weight=1)

win.mainloop()  #ctk mainloop