#!/usr/bin/env python3e

"""
Author: Priya 
Date: 
Description:
"""
from tkinter import *

win = Tk()
win.title('Hello World Program')
win.geometry('900x500')
mybutton = Button(win, text = 'press me')
mybutton.pack()
mybutton['width'] = 50 
mybutton['background'] = '#FFA500'
mybutton['foreground'] = '#FF0000'

menubar_top = Menu(win)
win.config(menu = menubar_top)
file_menu = Menu(menubar_top, tearoff = 1) 
file_menu.add_command(label = 'Open...') 
file_menu.add_command(label = 'Save') 
file_menu.add_command(label = 'Save as') 
file_menu.add_command(label = 'Add personel', background='#FF0000') 
file_menu.add_separator() 
file_menu.add_command(label = 'Close')

menubar_top.add_cascade(label = 'File', menu = file_menu)
#file_menu.add_command(label = 'save', background='#FF0000')
file_menu.add_command(label = 'save', stat='disabled') 
myentry = Entry(win)
myentry.pack()
my_text = myentry.get()
myentry.insert('0', 'Hello World.')
myentry.insert('end', 'End of text.')


win.mainloop()




