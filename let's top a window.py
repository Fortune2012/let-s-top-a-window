#import necessary libraries
from tkinter import *

#setting up main window
root = Tk()
root.geometry('400x300')
root.title('main')

#function to open new(top level) window
def topwin():
    #setting up top window
    top = Toplevel()
    top.geometry('180x100')
    top.title('top level')

    #adding a label widget to top window
    l2= Label(top,text = 'This is toplevel window')
    l2.pack()

    top.mainloop()

#adding a label and button widget to root (main) window
l = Label(root, text = 'this is the root window')
l.pack()
btn = Button(root, text= 'Click here to open another window', command = topwin)
btn.pack()
#arranging widgets
root.mainloop()