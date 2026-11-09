from  tkinter import *
from tkinter import ttk

window = Tk()
window.title('Test')

#Метод place для позиционирования
btn = ttk.Button(text='Click me')

#rel для относительных значений
#relx и rely - размещение относительно род. контейнера
# btn.place(relx=0.5,rely=0.5,anchor='center',width=150,height=30)

#relwidth и relheight - ширина и высота относительно род. контейнера
btn.place(relx=0.5,rely=0.5,anchor='center',relwidth=0.3,relheight=0.2)


window.mainloop()