#Create your first GUI window using Tkinter! Students will learn the basics of creating a graphical window, setting its title, and defining its size. This is the foundation for building interactive desktop applications.

from tkinter import *
#Creating my apllication window
window = Tk()
window.title("My first GUI window")
window.geometry("500x600")
window.mainloop()