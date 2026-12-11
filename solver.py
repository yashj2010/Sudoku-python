#solver.py

#imports
from CTkMessagebox import CTkMessagebox #message box for invalid input mesages
import customtkinter as ct #for GUI
import subprocess #For going back to main
from PIL import Image #For images
from datetime import datetime, timedelta #For timeout 

ct.set_appearance_mode("system") #System default ligth/dark mode

win = ct.CTk() #creaing window and ctk object
win.title("Play Sudoku") #Setting win title

#window dimension
WIN_WIDTH=600
WIN_HEIGHT=650
win.geometry(f"{WIN_WIDTH}x{WIN_HEIGHT}")
win.resizable(False, False) #dont allow resizing of window

#Board GUI constants
CELL_WIDTH=50
CELL_HEIGHT=50

GROUP_PADDING=5

BOARD_WIDTH=(CELL_WIDTH*9)+GROUP_PADDING*2
BOARD_HEIGHT=(CELL_HEIGHT*9)+GROUP_PADDING*2

BOARD_BORDER_WIDTH=(CELL_WIDTH*9)+GROUP_PADDING*4
BOARD_BORDER_HEIGHT=(CELL_HEIGHT*9)+GROUP_PADDING*4






last_clicked=(0,0) #global last clicked var
board=[[]] #global board var

def create_blank_board(): # return 9x9 2d array full of zeros
        return [
        [0,0,0,0,0,0,0,0,0],
        [0,0,0,0,0,0,0,0,0],
        [0,0,0,0,0,0,0,0,0],
        [0,0,0,0,0,0,0,0,0],
        [0,0,0,0,0,0,0,0,0],
        [0,0,0,0,0,0,0,0,0],
        [0,0,0,0,0,0,0,0,0],
        [0,0,0,0,0,0,0,0,0],
        [0,0,0,0,0,0,0,0,0]
        ]

board=create_blank_board()
old_board=create_blank_board()
filled_pos=[] #global filled positions

def get_board(buttons): #convert button board to numebers
        num_board=create_blank_board()
        for i in range(9):
            for j in range(9):
                val=buttons[i][j].cget("text")
                if str(val).isdigit():
                    num_board[i][j]=int(val)
                else:
                    num_board[i][j]=0
        return num_board 

def is_valid(board, row, col, num): #check if a number is valid at a certain position 
        for i in range(9):
            if board[row][i] == num or board[i][col] == num:
                return False
        start_row, start_col = 3 * (row // 3), 3 * (col // 3)
        for i in range(3):
            for j in range(3):
                if board[start_row + i][start_col + j] == num:
                    return False
        return True


timed_out=False
def solve_sudoku(board,start_time): #solves a sudoku
    global timed_out
    timed_out=False
    def solve(board,start_time):
        global timed_out
        for row in range(9):
            for col in range(9):
                if board[row][col] == 0:
                    for num in range(1, 10):
                        if is_valid(board, row, col, num): 
                            board[row][col] = num
                            if solve(board,start_time): #break out only when the sudoku is solved
                                return True
                            board[row][col] = 0
                    
                    if ((datetime.now()-start_time)>timedelta(seconds=10)): #10 second time out if there is an invalid input
                        timed_out=True
                        break
                    return False
        return True

    solved_board=board

    if solve(solved_board,start_time) and timed_out==False:
        return solved_board
    else:
        return None

def clicked(pos):
        global last_clicked
        last_clicked = pos

def show_solved_board(num_board): #show board
    global win

    for i in range(9):
        for j in range(9):
            value=' ' if num_board[i][j] == 0 else num_board[i][j] #if 0 then ' ' else digit
            board[i][j].configure(text=value,fg_color=("white","#2179bc")) #change text
            

def create_sodoku_board(board): #create sudoku for a specified board
    global filled_pos

    game_board_border=ct.CTkFrame(win, width=BOARD_BORDER_WIDTH, height=BOARD_BORDER_HEIGHT,fg_color=("black","black"),bg_color="black")
    game_board_border.grid(column=0,row=1,padx=(WIN_WIDTH-BOARD_BORDER_WIDTH)//2,pady=10)

    game_board = ct.CTkFrame(game_board_border, width=BOARD_WIDTH, height=BOARD_HEIGHT, fg_color=("black","black"), bg_color="black" ,border_width=100, border_color=("black","black"))
    game_board.grid(padx=GROUP_PADDING,pady=GROUP_PADDING,sticky="nsew")
    game_board.grid_propagate(False)
    
    def clicked(pos): #update last clicked
        global last_clicked
        last_clicked = pos

    def change_val(num,pos): #change text of button
        board[pos[0]][pos[1]].configure(text=num)

    def disable_button(pos): #dissable button
        board[pos[0]][pos[1]].configure(state=ct.DISABLED,text_color_disabled=("black","white"),fg_color=("grey","#144870"))


    for i in range(9):
        for j in range(9):
            value=' ' if board[i][j] == 0 else board[i][j]
            board[i][j] = ct.CTkButton(game_board, text=value, text_color=("black","white"), font=("times new roman",20),width=CELL_WIDTH, height=CELL_HEIGHT, command=lambda i=i, j=j: clicked((i,j)), corner_radius=0, fg_color=("white","#2179bc"), hover_color="#d3d3d3",bg_color="black")

            if (i+1)%3==0 and i!=0 and j%3!=0:
                board[i][j].grid(row=i, column=j, padx=(0,GROUP_PADDING), pady=0, sticky="ne")
            if j%3==0 and j!=0 and i%3!=0:
                board[i][j].grid(row=i, column=j, padx=0, pady=(0,GROUP_PADDING),sticky="ne")
            if (i+1)%3==0 and j%3==0 and i!=0 and j!=0:
                board[i][j].grid(row=i, column=j, padx=(GROUP_PADDING,0), pady=(0,GROUP_PADDING),sticky="ne")
            else:
                board[i][j].grid(row=i, column=j, padx=0, pady=0, sticky="ne")

    for pos in filled_pos: #disable buttons
        disable_button(pos)


    #bind keys
    win.bind("1", lambda event: change_val(1, last_clicked))
    win.bind("2", lambda event: change_val(2, last_clicked))
    win.bind("3", lambda event: change_val(3, last_clicked))
    win.bind("4", lambda event: change_val(4, last_clicked))
    win.bind("5", lambda event: change_val(5, last_clicked))
    win.bind("6", lambda event: change_val(6, last_clicked))
    win.bind("7", lambda event: change_val(7, last_clicked))
    win.bind("8", lambda event: change_val(8, last_clicked))
    win.bind("9", lambda event: change_val(9, last_clicked))
    win.bind("<BackSpace>", lambda event: change_val(' ', last_clicked))
    win.bind("<Delete>", lambda event: change_val(' ', last_clicked))

    return board

def reset(): #called when reset buttton is clicked
    global board, win, old_board, num_board
    num_board = create_blank_board()#sets blank board
    board=create_sodoku_board(num_board) #displays blank boars
    return board
    

def is_valid_sudoku(board): #checks if soduku board is valid
    def is_valid_unit(unit): #checks if there are no duplicate values in a row, colunm or block
        new_unit = []
        for num in unit:
            if num != 0:
                new_unit.append(num)
        return len(new_unit) == len(set(new_unit))
    
    for i in range(9):
        # Check row
        row = board[i]
        if not is_valid_unit(row):
            return False
        
        # Check column
        col = []
        for j in range(9):
            col.append(board[j][i])
        if not is_valid_unit(col):
            return False
        
        # Check 3x3 block
        row_start, col_start = 3 * (i // 3), 3 * (i % 3)
        subgrid = []
        for r in range(3):
            for c in range(3):
                subgrid.append(board[row_start + r][col_start + c])
        if not is_valid_unit(subgrid):
            return False
    
    return True

def num_of_zeros(num_board): #returns number of zeros in the board
    count = 0
    for i in range(9):
        for j in range(9):
            if num_board[i][j] == 0:
                count+=1
    return count


def show_solution(): #called when show solution button is clicked
    global board, win, num_board
    filled_pos=[]

    def disable_button(pos): #disables button
        board[pos[0]][pos[1]].configure(state=ct.DISABLED,text_color_disabled=("black","white"),fg_color=("grey","#144870"))

    num_board = create_blank_board() #creating a blank board

    for i in range(9):
        for j in range(9):
            if board[i][j].cget("text") == ' ':
                value=0
            else:
                value=board[i][j].cget("text")

            num_board[i][j]=value

    for i in range(9):
        for j in range(9):
            if num_board[i][j]!=0:
                filled_pos.append((i,j))

    if is_valid_sudoku(num_board): #checks if it a valid soduku
        if 81-num_of_zeros(num_board)>19: #checks if atleast 20 digits are entered
            solved_board=solve_sudoku(num_board,datetime.now()) #solves the board
            if solved_board !=None: #checks if solving is correct
                show_solved_board(solved_board) #shows solved board
                for i in range(9):# disables all previously filled buttons
                    for j in range(9):
                        if (i,j) in filled_pos:
                            disable_button((i,j))
            else: #error popup messages
                CTkMessagebox(title="Invalid Board Inputed",message="Could not solve. Please reset board and enter a valid question",icon="cancel",option_1="Close")
        else:
            CTkMessagebox(title="Invalid Board Inputed",message="Please enter over 20 numbers to solve",icon="cancel",option_1="Close")
    else:
        CTkMessagebox(title="Invalid Board Inputed",message="Please re enter a valid board configuration",icon="cancel",option_1="Close")
    
#title
title=ct.CTkLabel(win,text="Sudoku Solver",font=("times new roman",30))
title.grid(column=0,row=0,sticky="news")

board=reset()#blank board

#Buttons
btn_frame=ct.CTkFrame(master=win,width=WIN_WIDTH,fg_color="transparent") #button frame
btn_frame.grid(column=0,row=2, pady=20)

reset_btn=ct.CTkButton(btn_frame,text='Reset',width=WIN_WIDTH//2-20,command=reset) #reset button
reset_btn.grid(column=0,row=0,padx=10)

show_answer_btn=ct.CTkButton(btn_frame,text='Show Solution',width=WIN_WIDTH//2-20,command=show_solution) #show answer button
show_answer_btn.grid(column=2,row=0,padx=10)

#Nav and help button
nav_frame=ct.CTkFrame(win,fg_color="transparent",width=WIN_WIDTH) #frame for bottom buttons
nav_frame.grid(column=0,row=4,pady=10,sticky='w')

def go_to_main(): # goes back to main screen, called when back_btn is clicked
    win.destroy() #destroy current win
    subprocess.run(['python', 'main.py']) #open main

#light/dark mode image
back_logo= ct.CTkImage(light_image = Image.open('back_black.png'), dark_image = Image.open('back_white.png'),size=(20,20))
back_btn=ct.CTkButton(nav_frame,image=back_logo,fg_color="transparent",text="",width=8,command=go_to_main) #back button
back_btn.grid(column=0,row=0,sticky="w")

def open_help(): #called when help button is pressesd
    import webbrowser #imports library to open website
    webbrowser.open('https://www.yours.co.uk/leisure/activities/how-to-play-sudoku/') #open sudoku rules website

#light/dark mode image
question_mark_logo= ct.CTkImage(light_image = Image.open('question_black.png'), dark_image = Image.open('question_white.png'),size=(20,20))
help_button=ct.CTkButton(nav_frame,image=question_mark_logo,fg_color="transparent",text='',width=8,command=open_help)
help_button.grid(column=1,row=0,sticky="w",padx=5)

win.mainloop() #ctk mainloop
