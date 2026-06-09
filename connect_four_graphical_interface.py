import tkinter as tk
from tkinter import messagebox


class FullColumnError(Exception):
    pass

def create_matrix(rows,cols):
    return [[0 for _ in range(cols)] for _ in range(rows)]
def place_player_choice(ma, c, player_num):
    for r in range(len(ma)-1, -1, -1):
        if ma[r][c] == 0:
            ma[r][c] = player_num
            return r,c
    raise FullColumnError

def is_player_num(matrix,r,c,player_num):
    if r<0 or c < 0 or r >= len(matrix) or c >= len(matrix[0]):
        return False
    return matrix[r][c] == player_num

def is_vertical_win(matrix, r, c, player_num, slots=4):
    return all(is_player_num(matrix,r+idx,c, player_num) for idx in range(slots))

def is_horizontal_win(matrix, r, c, player_num, slots=4):
    filled  = 1

    for idx in range(1, slots):
        if is_player_num(matrix,r,c + idx,player_num):
            filled += 1
        else:
            break
    for idx in range(1, slots):
        if is_player_num(matrix, r, c -idx, player_num):
            filled += 1
        else:
            break
    return filled >= slots

def is_right_diagonal_win(matrix, r, c, player_num, slots=4):
    filled  = 1

    for idx in range(1, slots):
        if is_player_num(matrix,r - idx,c + idx,player_num):
            filled += 1
        else:
            break
    for idx in range(1, slots):
        if is_player_num(matrix, r + idx, c -idx, player_num):
            filled += 1
        else:
            break
    return filled >= slots

def is_left_diagonal_win(matrix, r, c, player_num, slots=4):
    filled  = 1

    for idx in range(1, slots):
        if is_player_num(matrix,r - idx,c - idx,player_num):
            filled += 1
        else:
            break
    for idx in range(1, slots):
        if is_player_num(matrix, r + idx, c +idx, player_num):
            filled += 1
        else:
            break
    return filled >= slots


def is_winner(matrix, r, c, player_num, slots=4):
    return any(
        [is_vertical_win(matrix, r, c, player_num, slots),
        is_horizontal_win(matrix, r, c, player_num, slots),
        is_right_diagonal_win(matrix, r, c, player_num, slots),
        is_left_diagonal_win(matrix, r, c, player_num, slots)]
    )

def update_ui(labels, r, c, p_num):
    color = "red" if p_num == 1 else "green"
    labels[r][c].config(bg=color)

def reset_game(ma, labels,default_bg):
    for r in range(len(ma)):
        for c in range(len(ma[0])):
            ma[r][c] = 0
            labels[r][c].config(bg=default_bg)



def handle_click(ma, labels, col_num, player_num, counter, rows, cols,slots,default_bg):
    try:
        row, col = place_player_choice(ma, col_num, player_num)
        update_ui(labels, row, col_num, player_num)

        if is_winner(ma,row, col_num, player_num, slots):
            messagebox.showinfo("Game over", f"The winner is Player {player_num}")
            reset_game(ma, labels,default_bg)
            return 1, 0

        counter += 1
        if rows * cols == counter:
            messagebox.showinfo("Game over", f"Draw!")
            reset_game(ma, labels,default_bg)
            return 1, 0


        return 2 if player_num ==1 else 1, counter
    except FullColumnError:
        messagebox.showerror("Invalid move", "This column is full. Please, select another")
    return player_num, counter


def create_gui(root,rows,cols,slots=4):
    matrix = create_matrix(rows, cols)
    labels = [[tk.Label(root, text=" ",width=8, height=4,  relief="solid") for _ in range(cols)]for _ in range(rows)]
    default_bg = labels[0][0].cget("bg")
    for row in range(rows):
        for col in range(cols):
            labels[row][col].grid(row=row + 1 ,column=col)

    player_state = {
        "player_num": 1, "counter": 0
    }

    def on_click(col_num, p_state):
        p_state["player_num"],player_state["counter"] = handle_click(matrix,labels, col_num, player_state["player_num"], player_state["counter"], rows, cols, slots,default_bg)

    buttons = [tk.Button(root, text="↓", width=5, height=4, bg="yellow",
                         command = lambda c_indx=col: on_click(c_indx, player_state)
                             ) for col in range(cols)]
    for col, button in enumerate(buttons):
        button.grid(row=0,column=col)

def start_game():
    root = tk.Tk()
    root.title("Connect Four")


    rows, cols, slots = 6, 7, 4

    create_gui(root,rows, cols,slots)


    root.mainloop()



if __name__ == "__main__":
    start_game()