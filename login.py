from tkinter import *
from tkinter import messagebox


def login():

    if username_entry.get() == 'Admin' and password_entry.get() == '1234':

        window.destroy()

        import Dashboard

    else:

        messagebox.showerror('Error', 'Invalid Username or Password')


window = Tk()

window.title('Login')

window.geometry('1530x760+0+0')

window.config(bg='#f0f4f7')

login_frame = Frame(
    window,
    bg='white',
    bd=5,
    relief=RIDGE
)

login_frame.place(x=430, y=120, width=400, height=420)

heading = Label(
    login_frame,
    text='Login System',
    font=('times new roman', 28, 'bold'),
    bg='white',
    fg='#0f4d7d'
)

heading.pack(pady=40)


username_entry = Entry(
    login_frame,
    font=('times new roman', 18),
    bg='lightyellow'
)

username_entry.pack(pady=20, ipadx=40, ipady=8)


password_entry = Entry(
    login_frame,
    font=('times new roman', 18),
    bg='lightyellow',
    show='*'
)

password_entry.pack(pady=20, ipadx=40, ipady=8)


login_button = Button(
    login_frame,
    text='LOGIN',
    font=('times new roman', 18, 'bold'),
    bg='#0f4d7d',
    fg='white',
    command=login
)

login_button.pack(pady=30, ipadx=20, ipady=5)

window.mainloop()