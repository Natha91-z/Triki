import tkinter as tk
from tkinter import messagebox


# Variables del juego
player = "X"
game_over = False

# Funcion para saber si hay un ganador
def check_winner():
    for i in range(3):
        if buttons[i][0]["text"] == buttons[i][1]["text"] == buttons[i][2]["text"] != "":
            return buttons[i][0]["text"]
        if buttons[0][i]["text"] == buttons[1][i]["text"] == buttons[2][i]["text"] != "":
            return buttons[0][i]["text"]
    if buttons[0][0]["text"] == buttons[1][1]["text"] == buttons[2][2]["text"] != "":
        return buttons[0][0]["text"]
    if buttons[0][2]["text"] == buttons[1][1]["text"] == buttons[2][0]["text"] != "":
        return buttons[0][2]["text"]
    return None

def button_click(row, col):
    global player, game_over
    if buttons[row][col]["text"] == "" and not game_over:
        buttons[row][col]["text"] = player
        buttons[row][col]["bg"] = '#37474f' if player == "X" else '#455A64'
        winner = check_winner()
        if winner:
            messagebox.showinfo("Juego terminado", f"¡{winner} ha ganado!")
            game_over = True
        elif all(buttons[row][col]["text"] != "" for row in range(3) for col in range(3)):
            messagebox.showinfo("Juego terminado", "¡Es un empate!")
            game_over = True
        else:
            player = "O" if player == "X" else "X"
            
            
def reset_game():
    global player, game_over
    player = "X"
    game_over = False
    for row in range(3):
        for col in range(3):
            buttons[row][col]["text"] = ""
            buttons[row][col]["bg"] = '#263238'
                
                
root = tk.Tk()
root.title("Triki")           
root.configure(bg='#263238')
root.geometry("410x460")

frame = tk.Frame(root, bg='#263238')
frame.place(relx=0.5, rely=0.5, anchor=tk.CENTER)

buttons = [[tk.Button(frame, text="", font=("Arial", 24), width=5, height=2, bg='#263238', fg='white', command=lambda r=row, c=col: button_click(r, c)) for col in range(3)] for row in range(3)]
for row in range(3):
    for col in range(3):
        buttons[row][col].grid(row=row, column=col, padx=5, pady=5)
        
reset_button = tk.Button(root, text="Reiniciar", font=("Arial", 14), bg='#37474f', fg='white', command=reset_game)
reset_button.place(relx=0.5, rely=0.9, anchor=tk.CENTER)

root.mainloop()
 