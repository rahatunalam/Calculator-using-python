import tkinter as tk

expression = ""
def on_click(char):
    global expression
    if char == "C":
        expression = ""
    elif char == "←":
        expression = expression[:-1]
    elif char == "=":
        try:
            result = str(eval(expression))
            expression = result
        except:
            expression = "Error"
    else:
        expression += str(char)
    input_text.set(expression)

def create_button(button_frame):
    buttons=[
        ('C','←','%','/'),
        ('7','8','9','*'),
        ('4','5','6','-'),
        ('1','2','3','+'),
        ('00','0','.','=')
    ]

    for row in buttons:
        row_frame = tk.Frame(button_frame)
        row_frame.pack(expand=True,fill="both")
        for btn_text in row:
            btn = tk.Button(row_frame,text=btn_text,font=('arial',18),
                            relief=tk.GROOVE,border=0,bg='#f0f0f0',activebackground='#d4d4d4',
                            command=lambda x=btn_text: on_click(x))
            btn.pack(side="left",expand=True,fill="both",padx=2,pady=2)
def calculator(Root):

    root = Root
    root.title("GUI Calculator")
    root.geometry("400x500")
    root.resizable(False,False)

    global input_text
    input_text = tk.StringVar()

    input_frame = tk.Frame(root,height=50,bg='lightgray')
    input_frame.pack(fill="both")

    input_filed = tk.Entry(input_frame,font=('arial',24,'bold'),
                           textvariable=input_text,justify="right",bd=10,relief=tk.FLAT,bg="white")
    input_filed.pack(fill="both",padx=10,pady=20)

    button_frame = tk.Frame(root)
    button_frame.pack()

    create_button(button_frame)



if __name__ == '__main__':
    root = tk.Tk()
    calculator(root)
    root.mainloop()

