from tkinter import *
def button_press(num):
    global equation_text
    equation_text=equation_text+str(num)
    equation_label.set(equation_text)
def equal():
    global equation_text
    try:
        total=str(eval(equation_text))
        equation_label.set(total)
        equation_text=total
    except SyntaxError:
        equation_label.set("Syntax error")
        equation_text=""
    except ZeroDivisionError:
        equation_label.set("Arithematic error")
        equation_text=""
def clear():
    global equation_text
    equation_text=""
    equation_label.set(equation_text)
    print("All text is clear")
window=Tk()
window.geometry("400x400")
window.title("Calculator")
equation_text=''
equation_label=StringVar()
label=Label(window,textvariable=equation_label,bg='white',height=3,width=40,font=('consolas',10))
label.pack()
frame=Frame(window)
frame.pack()
Button1=Button(frame,text=1,font=10,height=2,width=5,command=lambda: button_press(1)).grid(row=0,column=0)
Button2=Button(frame,text=2,font=10,height=2,width=5,command=lambda: button_press(2)).grid(row=0,column=1)
Button3=Button(frame,text=3,font=10,height=2,width=5,command=lambda: button_press(3)).grid(row=0,column=2)
plusButton=Button(frame,text='+',font=10,height=2,width=5,command=lambda: button_press('+')).grid(row=0,column=4)
Button4=Button(frame,text=4,font=10,height=2,width=5,command=lambda: button_press(4)).grid(row=1,column=0)
Button5=Button(frame,text=5,font=10,height=2,width=5,command=lambda: button_press(5)).grid(row=1,column=1)
Button6=Button(frame,text=6,font=10,height=2,width=5,command=lambda: button_press(6)).grid(row=1,column=2)
minusButton=Button(frame,text='-',font=10,height=2,width=5,command=lambda: button_press('-')).grid(row=1,column=4)
Button7=Button(frame,text=7,font=10,height=2,width=5,command=lambda: button_press(7)).grid(row=2,column=0)
Button8=Button(frame,text=8,font=10,height=2,width=5,command=lambda: button_press(8)).grid(row=2,column=1)
Button9=Button(frame,text=9,font=10,height=2,width=5,command=lambda: button_press(9)).grid(row=2,column=2)
multipleButton=Button(frame,text='*',font=10,height=2,width=5,command=lambda: button_press('*')).grid(row=2,column=4)
Button0=Button(frame,text=0,font=10,height=2,width=5,command=lambda: button_press(0)).grid(row=3,column=0)
decimal=Button(frame,text='',font=10,height=2,width=5,command=lambda: button_press('.')).grid(row=3,column=1)
equalButton=Button(frame,text='=',font=10,height=2,width=5,command=equal).grid(row=3,column=2)
divideButton=Button(frame,text='/',font=10,height=2,width=5,command=lambda: button_press('/')).grid(row=3,column=4)
clear=Button(window,text='clear',width=17,font=10,command=clear)
clear.pack()
#btn_1.place(x=0,y=0)
window.mainloop()
