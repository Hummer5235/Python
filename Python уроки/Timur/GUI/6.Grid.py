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
for row in range(5):
    window.columnconfigure(index=row, weight=1)
for column in range(4):
    window.columnconfigure(index=column, weight=1)

for row in range(5):
    for column in range(4):
        Button = ttk.Button(text=f'строка и слобец{(row,column)}')
        Button.grid(row=row,column=column,padx=5,pady=5,ipadx=5,ipady=5)




window.mainloop()