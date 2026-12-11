#genarator.py

#imports
import customtkinter as ct #for GUI
import random #for random genration
import subprocess #for opening main
from PIL import Image #for displaying images

ct.set_appearance_mode("system")  #setting the dark/light mode to system default

win = ct.CTk() #creating customtkinter object and window
win.title("Play Sudoku") #setting the window title

#window dimensions
WIN_WIDTH=600
WIN_HEIGHT=700
win.geometry(f"{WIN_WIDTH}x{WIN_HEIGHT}")
win.resizable(False, False) #keeping the window size fixed so user cant resize it and ruin GUI

#constants for sudoku board gui
CELL_WIDTH=50
CELL_HEIGHT=50

GROUP_PADDING=5

BOARD_WIDTH=(CELL_WIDTH*9)+GROUP_PADDING*2
BOARD_HEIGHT=(CELL_HEIGHT*9)+GROUP_PADDING*2

BOARD_BORDER_WIDTH=(CELL_WIDTH*9)+GROUP_PADDING*4
BOARD_BORDER_HEIGHT=(CELL_HEIGHT*9)+GROUP_PADDING*4


last_clicked=(0,0) #global var to store last clicked button pos
board=[[]] #global board var


def create_blank_board(): #creates 9x9 2d array with zeros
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


board=create_blank_board() #creating blank board
old_board=create_blank_board() #creating blank board
filled_pos=[] #global var for positions which are filled


def get_board(buttons): #converts the button board to a number board with 0 as blank, return 9x9 2d array
        num_board=create_blank_board()
        for i in range(9):
            for j in range(9):
                val=buttons[i][j].cget("text")
                if str(val).isdigit():
                    num_board[i][j]=int(val)
                else:
                    num_board[i][j]=0
        return num_board 

def solve_sudoku(board):#function to solve the sudoku

    def is_valid(board, row, col, num): #Checks if a number is correct at a certain position
        for i in range(9):
            if board[row][i] == num or board[i][col] == num:
                return False
        start_row, start_col = 3 * (row // 3), 3 * (col // 3)
        for i in range(3):
            for j in range(3):
                if board[start_row + i][start_col + j] == num:
                    return False
        return True

    def solve(board): #recusive function. Returns true when it board is solved.
        for row in range(9):
            for col in range(9):
                if board[row][col] == 0:
                    for num in range(1, 10):
                        if is_valid(board, row, col, num):
                            board[row][col] = num
                            if solve(board):
                                return True
                            board[row][col] = 0
                    return False
        return True

    board=board
    #returning board, none if couldnt solve
    if solve(board):
        return board
    else:
        return None


def clicked(pos): #updates last clicked when a button on the board is clicked
        global last_clicked
        last_clicked = pos


def show_solved_board(game_board): # displays solved board
    global last_clicked, win, board

    for i in range(9):
        for j in range(9):
            board[i][j].configure(text=game_board[i][j],fg_color=("white","#2179bc")) #changes text and button color
            

def create_sodoku(win,difficulty):
    global filled_pos

    #creating frame of game board with border
    game_board_border=ct.CTkFrame(win, width=BOARD_BORDER_WIDTH, height=BOARD_BORDER_HEIGHT,fg_color=("black","black"),bg_color="black")
    game_board_border.grid(column=0,row=1,padx=(WIN_WIDTH-BOARD_BORDER_WIDTH)//2,pady=10)

    game_board = ct.CTkFrame(game_board_border, width=BOARD_WIDTH, height=BOARD_HEIGHT, fg_color=("black","black"), bg_color="black" ,border_width=100, border_color=("black","black"))
    game_board.grid(padx=GROUP_PADDING,pady=GROUP_PADDING,sticky="nsew")
    game_board.grid_propagate(False)

    board= create_blank_board()#creating a blank 9x9 array

    def generate_sudoku(difficulty):

        def is_valid(board, row, col, num): #Checks if a number is correct at a certain position
            for i in range(9):#checks for row and colunm
                if board[row][i] == num or board[i][col] == num:
                    return False
            #checks for a 3x3 block
            box_row, box_col = 3 * (row // 3), 3 * (col // 3)
            for i in range(3):
                for j in range(3):
                    if board[box_row + i][box_col + j] == num:
                        return False
            return True

        def fill_board(board): #fills board with random config
            for row in range(9):
                for col in range(9):
                    if board[row][col] == 0: #if blank
                        nums = list(range(1, 10))
                        random.shuffle(nums)
                        for num in nums:
                            if is_valid(board, row, col, num):
                                board[row][col] = num
                                if fill_board(board): #keep filling board until it is full and valid
                                    return True
                                board[row][col] = 0
                        return False
            return True

        def remove_numbers(board, attempts=40): #removes random values from completed board according to difficulty
            positions = []
            for i in range(attempts):# loop for number of positions to pe removed
                row, col = random.randint(0, 8), random.randint(0, 8) #random position
                while board[row][col] == 0: #keep generating values if the value is 0 until a non zero value is found
                    row, col = random.randint(0, 8), random.randint(0, 8)
                positions.append((row, col))#append to removed list
                board[row][col] = 0 #set as blank
            return positions

        fill_board(board) #filling board with random but 
        filled_positions = []

        for r in range(9):
            for c in range(9):
                if board[r][c] != 0:
                    filled_positions.append((r, c))
        
        removed_positions = remove_numbers(board,difficulty)

        updated_filled_positions = []
        for pos in filled_positions:
            if pos not in removed_positions: #if is filled position
                updated_filled_positions.append(pos) 
        
        return board, updated_filled_positions

    
    board, filled_pos = generate_sudoku(difficulty) # generating sudoku

    def change_val(num,pos): #change the button text
        board[pos[0]][pos[1]].configure(text=num)

    def disable_button(pos): #disable puton at a given pos, and change color to grey
        board[pos[0]][pos[1]].configure(state=ct.DISABLED,text_color_disabled=("black","white"),fg_color=("grey","#144870"))

    #display the board
    for i in range(9):
        for j in range(9):
            value=' ' if board[i][j] == 0 else board[i][j] #sets 0 to ' ' and keeps numbers the same
            #creating the button with formating
            board[i][j] = ct.CTkButton(game_board, text=value, text_color=("black","white"), font=("times new roman",20),width=CELL_WIDTH, height=CELL_HEIGHT, command=lambda i=i, j=j: clicked((i,j)), corner_radius=0, fg_color=("white","#2179bc"), hover_color="#d3d3d3",bg_color="black")
            
            if (i+1)%3==0 and i!=0 and j%3!=0: #if on the horizontal edge of a 3x3 block add horizontal padding and place
                board[i][j].grid(row=i, column=j, padx=(0,GROUP_PADDING), pady=0, sticky="ne")
            if j%3==0 and j!=0 and i%3!=0: #if on vertical edge and veritcal padding
                board[i][j].grid(row=i, column=j, padx=0, pady=(0,GROUP_PADDING),sticky="ne")
            if (i+1)%3==0 and j%3==0 and i!=0 and j!=0: #if on the coner add both vertical and horizontal padding
                board[i][j].grid(row=i, column=j, padx=(GROUP_PADDING,0), pady=(0,GROUP_PADDING),sticky="ne")
            else: #if in middle add no padding
                board[i][j].grid(row=i, column=j, padx=0, pady=0, sticky="ne")

    for pos in filled_pos: #dissable all the filled buttons
        disable_button(pos)


    #bind keys to change value of a button when clicked
    win.bind("1", lambda event: change_val(1, last_clicked))
    win.bind("2", lambda event: change_val(2, last_clicked))
    win.bind("3", lambda event: change_val(3, last_clicked))
    win.bind("4", lambda event: change_val(4, last_clicked))
    win.bind("5", lambda event: change_val(5, last_clicked))
    win.bind("6", lambda event: change_val(6, last_clicked))
    win.bind("7", lambda event: change_val(7, last_clicked))
    win.bind("8", lambda event: change_val(8, last_clicked))
    win.bind("9", lambda event: change_val(9, last_clicked))
    win.bind("0", lambda event: change_val(0, last_clicked))
    win.bind("<BackSpace>", lambda event: change_val('', last_clicked))
    win.bind("<Delete>", lambda event: change_val('', last_clicked))

    return board

def create_new_game(): #called when new game btn is clicked
    global board, win, old_board
    board = create_sodoku(win,int(diff_slider.get())) #passing slider value as difficulty
    old_board = get_board(board) #storing unsolved board

def solve_current_game(): #called when solve current game is called
    global board, win,old_board

    def disable_button(pos):
        board[pos[0]][pos[1]].configure(state=ct.DISABLED,text_color_disabled=("black","white"),fg_color=("grey","#144870"))

    solved_board=solve_sudoku(old_board) #passing orignal board into solved board
    
    if board!=None: 
        show_solved_board(solved_board) #displaying the solved board
        for pos in filled_pos: # disabling buttons which were aldredy shown
            disable_button(pos)
    else:
        return None
    

def check_game(): #checks if user answer is correct
    global board, win, old_board, filled_pos
    def is_valid_block(block):#checks if a block is valid
            return sorted(block) == list(range(1, 10))
    
    def disable_button(pos): # disables button
        board[pos[0]][pos[1]].configure(state=ct.DISABLED,text_color_disabled=("black","white"),fg_color=("grey","#144870"))

    
    for i in range(9):
        for j in range(9):
            board[i][j].configure(fg_color=("white","#2179bc"))
            if (i,j) in filled_pos:
                disable_button((i,j))
    
    def check_sudoku_solution(board): #returns if board is, wrong, incomplete or correct
        for row in board:
            if 0 in row:
                return "incomplete"
            if not is_valid_block(row):
                return "wrong"

        for col in range(9):
            if not is_valid_block([board[row][col] for row in range(9)]):
                return "wrong"

        for i in range(3):
            for j in range(3):
                block = [board[row][col] for row in range(3 * i, 3 * i + 3) for col in range(3 * j, 3 * j + 3)]
                if not is_valid_block(block):
                    return "wrong"

        return "correct"
    
    def is_number_correct(board, row, col): #checks if a certain position is correct or wrong
        num = board[row][col]
        board[row][col] = 0  # Temporarily clear the cell to validate
        for i in range(9):
            if board[row][i] == num or board[i][col] == num:
                board[row][col] = num  # Restore the value
                return False

        start_row, start_col = 3 * (row // 3), 3 * (col // 3)
        for i in range(3):
            for j in range(3):
                if board[start_row + i][start_col + j] == num:
                    board[row][col] = num  # Restore the value
                    return False

        board[row][col] = num  # Restore the original value
        return True

    
    num_board=get_board(board) #Getting number board

    if check_sudoku_solution(num_board)=="correct": #if correct
            for i in range(9):
                for j in range(9):
                    if (i,j) not in filled_pos:
                        board[i][j].configure(fg_color="green") #set cell color as green
                        
    elif check_sudoku_solution(num_board)=="incomplete": #incomplete
        for i in range(9):
            for j in range(9):
                if (i,j) not in filled_pos:
                    if num_board[i][j]==0: #if incomplete
                        board[i][j].configure(fg_color="orange") #set cell color as orange
                        
    elif check_sudoku_solution(num_board)=="wrong": #if wrong
        for i in range(9):
            for j in range(9):
                if (i,j) not in filled_pos:
                    if is_number_correct(num_board,i,j): #if pos is correct
                        pass
                    else: #else if not correct
                        board[i][j].configure(fg_color="red") # set color red





#title
title=ct.CTkLabel(win,text="Sudoku Game",font=("times new roman",30))
title.grid(column=0,row=0,sticky="news")

#generate and display blank board
board=create_sodoku(win,81)

#slider
slider_frame=ct.CTkFrame(master=win,width=WIN_WIDTH,fg_color="transparent") #slider frame
slider_frame.grid(column=0,row=2, pady=20)

easy_text=ct.CTkLabel(slider_frame,text="Easy") #easy lable
easy_text.grid(column=0,row=0)

#slider color
def slider_color(value):# sets slider color depending on its value. Called whenever slider value changes
        diff_slider.configure(progress_color="#{:02x}{:02x}{:02x}".format(int((value/70)*200),int(200-(value/70)*200),0))

#create slider
diff_slider=ct.CTkSlider(slider_frame,command=slider_color,from_=1,to=70,number_of_steps=70,fg_color="grey",progress_color="orange",width=WIN_WIDTH-100,height=30)
diff_slider.grid(column=1,row=0)

hard_text=ct.CTkLabel(slider_frame,text="Hard") #hard lable
hard_text.grid(column=2,row=0)

#Buttons
btn_frame=ct.CTkFrame(master=win,width=WIN_WIDTH,fg_color="transparent")
btn_frame.grid(column=0,row=3, pady=20)

new_game_btn=ct.CTkButton(btn_frame,text='Generate New Game',width=WIN_WIDTH//3-20,command=create_new_game)
new_game_btn.grid(column=0,row=0,padx=10)

check_answer_btn=ct.CTkButton(btn_frame,text='Check Solution',width=WIN_WIDTH//3-20,command=check_game)
check_answer_btn.grid(column=1,row=0,padx=10)

show_answer_btn=ct.CTkButton(btn_frame,text='Show Solution',width=WIN_WIDTH//3-20,command=solve_current_game)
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
