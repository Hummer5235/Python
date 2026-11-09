from tkinter import *
from tkinter import ttk

window = Tk()
window.title('Buttons test')
window.geometry("350x200")


button = ttk.Button(text='Click')
button2 = ttk.Button(text='Click2')
button3 = ttk.Button(text='Click3')





#fill = заполнение окна виджетом
# button.pack(expand=True,fill='both')
# button.pack(fill='x')
# button2.pack(expand=True,fill='both',padx=20,pady=20)

#pad... отступ от границ окна

#ipad... отступ содержимого внутри виджета
# button3.pack(ipadx=20,ipady=50)
# button3.pack(expand=True,fill='both',padx=[20,60],pady=20)

btn1 = ttk.Button(text="BOTTOM")
btn1.pack(side='bottom',fill='x')

btn2 = ttk.Button(text="RIGHT")
btn2.pack(side='right',fill='y')

btn3 = ttk.Button(text="LEFT")
btn3.pack(side='left',fill='y')

btn4 = ttk.Button(text="TOP")
btn4.pack(side='top',fill='x')






#Размещение лесенкой
# for i in range(10):
#     button = ttk.Button(text='Click')
#     button.pack(fill='both',padx=[20,60*i],pady=20)

window.mainloop()