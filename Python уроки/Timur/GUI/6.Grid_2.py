# Метод grid() позволяет поместить виджет в определенную ячейку условной сетки или грида.
#
# Метод grid применяет следующие параметры:
#
# column: номер столбца, отсчет начинается с нуля
#
# row: номер строки, отсчет начинается с нуля
#
# columnspan: сколько столбцов должен занимать элемент
#
# rowspan: сколько строк должен занимать элемент
#
# ipadx и ipady: отступы по горизонтали и вертикали соответственно от границ элемента до его содержимого
#
# padx и pady: отступы по горизонтали и вертикали соответственно от границ ячейки грида до границ элемента
#
# sticky: выравнивание элемента в ячейке, если ячейка больше элемента. Может принимать значения n, e, s, w, ne, nw, se, sw, которые указывают соответствующее направление выравнивания

from tkinter import *
from tkinter import ttk

window = Tk()
window.title('Test')
# window.geometry('350x250')

#Столбцы распределяются по всей ширине контейнера в соответствии со своим весом.
for row in range(2):
    window.columnconfigure(index=row, weight=1)
for column in range(2):
    window.columnconfigure(index=column, weight=1)

btn1 = ttk.Button(text='button 1')

#columnspan - растягиваем на 2 столбца
# btn1.grid(row=0,column=0,columnspan=2,ipadx=70,ipady=5, padx=5,pady=5)
#
# btn2 = ttk.Button(text='button 2')
# btn2.grid(row=1,column=0,ipadx=70,ipady=5, padx=5,pady=5)
#
# btn3 = ttk.Button(text='button 3')
# btn3.grid(row=1,column=1,ipadx=70,ipady=5, padx=5,pady=5)

#rowspan - растягиваем на 2 строки
btn1.grid(row=0,column=1,rowspan=2,ipadx=5,ipady=70, padx=5,pady=5)

btn2 = ttk.Button(text='button 2')
btn2.grid(row=0,column=0,ipadx=70,ipady=5, padx=5,pady=5)

btn3 = ttk.Button(text='button 3')
btn3.grid(row=1,column=0,ipadx=70,ipady=5, padx=5,pady=5)


window.mainloop()