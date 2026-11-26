from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk
window = Tk()
window.title('My Photos')
window.geometry('1000x1000')

title = Label(window, text='My Photos', fg='white', bg='purple', width=40)
title.pack(pady=10)
img_file = Image.open('C:\\Users\\ajayk\\OneDrive\\Documents\\Codingul Codes\\Codingal Activities\\Module.8\\img.jpg')
img_file = img_file.resize((300, 180))
photo = ImageTk.PhotoImage(img_file)
pic = Label(window, image=photo)
pic.pack(pady=5)

def show_message():
    messagebox.showinfo('Great!', 'You clicked the Photo')
msg_btn = Button(window, text='Click To Interract', bg='blue', fg='white', command=show_message)
msg_btn.pack(pady=5)

def show_details():
    top = Toplevel()
    top.title('Photo Details')
    top.geometry('200x120')
    info = Label(top, text='Taken on: (date)')
    info.pack(pady=10)
    place = Label(top, text='Location: (location)')
    place.pack()
    top.mainloop()
details_btn = Button(window, text='See Details', bg='green', fg='white', command=show_details)
details_btn.pack(pady=5)

window.mainloop()