
#interfaz tkinter ------------------------------------------------------------

import tkinter as tk
from tkcalendar import DateEntry
from tkinter import ttk
from datetime import date
import time
from tkinter import Tk, Label, Entry, PhotoImage


ventana = tk.Tk()


ventana.title("Aerolineas Arg")
ventana.geometry("700x690+400+200")
ventana.resizable(True, True)
ventana.iconbitmap("logo.ico")
ventana.configure(background="#0e6fba")

#------------------------------------------------------------------
headder = tk.Frame(ventana, bg="#0e6fba", )
headder.grid(padx=10, pady=10)

titulo = tk.Label(headder, text=" Aerolineas Argentinas")
titulo.configure(fg="blue", bg="#0e6fba", font=("Arial", 17, "bold"))
titulo.grid(row=1, column=0,pady=5, padx=5)


etiqueta= tk.Label(headder, text="hora")
etiqueta.configure(fg="black", bg="#0e6fba", font=("Arial", 12, "bold"))
etiqueta.grid(row=1, column=2,pady=5, padx=5)

def actualizar_hora():
    etiqueta.config(text=time.strftime(" Hora: %H:%M:%S"))
    ventana.after(1000, actualizar_hora)

actualizar_hora()

#------------------------------------------------------------------
labelframe= tk.LabelFrame(ventana, text="reservacion de vuelo", bg="#60b3f3", padx=10, pady=10) #dondeva
labelframe.configure(width=700,height=850)
labelframe.configure(fg="black", font=("Arial", 12, "bold"))
labelframe.grid(padx=5, pady=5) #llamar




#------------------------------------------------------------------

formulario = tk.Frame(labelframe, bg="#60b3f3")
formulario.pack(pady=5, padx=5)

#---

destino=tk.Label(formulario, text="Destino", bg="#2a75ae", width=20)
destino.grid(row=1, column=0, )


destino_var= tk.StringVar(formulario)
destino_var.set("elegir destino")  # valor por defecto


opcionesd = ["Bogota - Colombia", "Sao Paulo - Brasil", "Montevideo - Uruguay","Santiago - Chile", "Caracas - Venezuela"]

menu_destino = tk.OptionMenu(formulario, destino_var, *opcionesd)
menu_destino.configure(width=27)
menu_destino.grid(row=1, column=1,  padx=5, pady=5)



#---
fecha= tk.Label(formulario, text="tipo de vieaje", bg="#2a75ae", width=20)
fecha.grid(row=2, column=0,  padx=5, pady=5)

variable_control = tk.IntVar()


def tipo_V():

    global fecha_entry1, fecha_entry2, tipo_viaje, opcion

    for widget in formulario.grid_slaves(row=3):
        widget.destroy()

    if(variable_control.get() == 1):
        fecha= tk.Label(formulario, text="fecha de ida ", bg="#2a75ae", width=20)
        fecha.grid(row=3, column=0,  padx=5, pady=5)


        fecha_entry1 = DateEntry(formulario,   width=27, background='darkblue', foreground='white', borderwidth=2, date_pattern='yyyy-mm-dd')
        fecha_entry1.grid(row =3, column = 1, padx= 5, pady=5)
        tipo_viaje = "ida"
        opcion=2

    elif(variable_control.get()  == 2):
        fecha= tk.Label(formulario, text="fecha de ida y vuelta ", bg="#3591d8", width=20)
        fecha.grid(row=3, column=0,  padx=5, pady=5)

        fecha_entry1 = DateEntry(formulario,   width=27, background='darkblue', foreground='white', borderwidth=2, date_pattern='yyyy-mm-dd')
        fecha_entry1.grid(row =3, column = 1, padx= 5, pady=5)

        fecha_entry2 = DateEntry(formulario,   width=27, background='darkblue', foreground='white', borderwidth=2, date_pattern='yyyy-mm-dd')
        fecha_entry2.grid(row =3, column = 2, padx= 5, pady=5)
        tipo_viaje = "ida_vuelta"
        opcion=1




opcion1 = tk.Radiobutton(formulario, text="viaje de ida", variable=variable_control, value= 1, command= tipo_V)
opcion2 = tk.Radiobutton(formulario, text="viaje de ida y vuelta", variable=variable_control, value= 2, command= tipo_V)

opcion1.grid(row=2, column=1, padx=5, pady=5)
opcion2.grid(row=2, column=2, padx=5, pady=5)


#---
hora=tk.Label(formulario, text="Horarios de salida", bg="#2a75ae", width=20)
hora.grid(row=4,column=0,  padx=5, pady=5 )

hora_var = tk.StringVar(formulario)
hora_var.set("Horas de salida")

opcionesh=["7:00 AM","10:00 AM","12:00 AM","15:00 PM","18:00 PM","22:00 PM"]

menu_hora=tk.OptionMenu(formulario, hora_var, *opcionesh)
menu_hora.configure(width=27)
menu_hora.grid(row=4, column=1, padx=5, pady=5)

#---


def guardar_info1():
    Destino = destino_var.get()

    print("Destino: ",Destino)

    if(variable_control.get() == 1):
        
        print("viaje de ida")

        Fecha = fecha_entry1.get()
        print("fecha: ",Fecha)

    elif(variable_control.get() == 2):
        print("viaje de ida y vuelta")

        Fecha1 = fecha_entry2.get()
        print("fecha de salida: ",Fecha1)

        Fecha2 = fecha_entry2.get()
        print("fecha de vuelta: ",Fecha2)

    Hora= hora_var.get()
    print(Hora)
    

btn1= tk.Button(formulario, text="Aceptar")
btn1.configure(fg="blue", bg="grey", font=("Arial", 12, "bold"))

btn1.grid(row=5, column=2, padx=5,pady=5)


#---
nombre=tk.Label(formulario, text="Nombre", bg="#2a75ae")
nombre.configure(width=20)
nombre.grid(row=6, column=0, padx=5, pady=5)

nombre1=tk.Entry(formulario)
nombre1.configure(width=27)
nombre1.insert(10, "Ingrese su nombre")
nombre1.grid(row=6, column=1, padx=5, pady=5)

#---
apellidoP=tk.Label(formulario, text="Apellido P", bg="#2a75ae")
apellidoP.configure(width=20)
apellidoP.grid(row=7, column=0, padx=5, pady=5)

apellidoP1=tk.Entry(formulario)
apellidoP1.configure(width=27)
apellidoP1.insert(0, "Ingrese su apellido paterno")
apellidoP1.grid(row=7, column=1, padx=5, pady=5)

#---
apellidoM=tk.Label(formulario, text="Apellido M", bg="#2a75ae")
apellidoM.configure(width=20)
apellidoM.grid(row=8, column=0, padx=5, pady=5)

apellidoM1=tk.Entry(formulario)
apellidoM1.configure(width=27)
apellidoM1.insert(0, "Ingrese su apellido materno")
apellidoM1.grid(row=8, column=1, padx=5, pady=5)

#--
def validar_telefono(X):
    return X.isdigit() and len(X) <= 10 or X == ""

tlf=tk.Label(formulario, text="Telefono", bg="#2a75ae")
tlf.configure(width=20)
tlf.grid(row=9, column=0, padx=5, pady=5)

validar_tlf=ventana.register(validar_telefono)

tlf1=tk.Entry(formulario, validate="key", validatecommand=(validar_tlf, "%P") )
tlf1.configure(width=27)
tlf1.grid(row=9, column=1, padx=5, pady=5)







#---
def guardar_info2():

    



    Nombre = nombre1.get()
    print("Nombre: ", Nombre)

    Apellidop = apellidoP1.get()
    print("Apellido Paterno: ", Apellidop)

    Apellidom = apellidoM1.get()
    print("Apellido Materno: ", Apellidom)

    Tlf = tlf1.get()
    print("Numero de tlf: ", Tlf)

btn2 = tk.Button(formulario, text="Aceptar")
btn2.configure(fg="blue", bg="grey", font=("Arial", 12, "bold"))

btn2.grid(row=10, column=2, padx=5, pady=5)







#---
m_pago=tk.Label(labelframe, text="Seleccione Metodo de pago", bg="#2a75ae", width=30)
m_pago.pack(pady=5)

formulario2 = tk.Frame(labelframe, bg="#60b3f3")
formulario2.pack(pady=5)

Metodo_pago = ""

def seleccionar_metodo_pago(metodo):
    global Metodo_pago
    Metodo_pago = metodo
    

def pago_efectivo():
    seleccionar_metodo_pago("Efectivo")

def pago_credito():
    seleccionar_metodo_pago("Tarjeta de Crédito")

def pago_debito():
    seleccionar_metodo_pago("Tarjeta de Débito")

def pago_pete():
    seleccionar_metodo_pago("Mercado pete")



btn3 = tk.Button(formulario2, text="Efectivo", width=20, command=pago_efectivo)
btn3.configure(fg="#55ff7f", bg="#a2b5c5", font=("Arial", 12, "bold"))
btn3.grid(row=1, column=0, padx=5, pady=5)

btn4 = tk.Button(formulario2, text="Tarjeta de Crédito", width=20, command=pago_credito)
btn4.configure(fg="#55ff7f", bg="#a2b5c5", font=("Arial", 12, "bold"))
btn4.grid(row=1, column=1, padx=5, pady=5)

btn5 = tk.Button(formulario2, text="Tarjeta de Débito", width=20, command=pago_debito)
btn5.configure(fg="#55ff7f", bg="#a2b5c5", font=("Arial", 12, "bold"))

btn5.grid(row=1, column=2, padx=5, pady=5)


def mp_pt():
    btn5 = tk.Button(formulario2, text="MERCADO PT", width=20, command=pago_pete)
    btn5.configure(fg="#ff0000", bg="#a2b5c5", font=("Arial", 12, "bold"))
    btn5.grid(row=3, column=1, padx=5, pady=5)




btn5 = tk.Button(formulario2, text="Otros metodos", width=20, command=mp_pt)
btn5.configure(fg="#ff0000", bg="#a2b5c5", font=("Arial", 12, "bold"))
btn5.grid(row=2, column=1, padx=5, pady=5)

#---
from tkinter import messagebox


def factura():
    guardar_info1()
    guardar_info2()
    print("Metodo de pago: ", Metodo_pago)
    messagebox.showinfo("info", "Reserva exito")
    




#----------------------------------------------------------
import sqlite3 



def conexionBBDD(): #creando la base de datos




    miConexion = sqlite3.connect("agencia.db")

    miCursor = miConexion.cursor()

    miCursor.execute('''
        CREATE TABLE DATOSUSUARIO
            (id	INTEGER NOT NULL,
            nombre	TEXT NOT NULL,
            apellidop	TEXT NOT NULL,
            apellidom	TEXT,
            telefono	TEXT NOT NULL,
            destino	TEXT NOT NULL,
            tipo_viaje	TEXT NOT NULL,
            fecha_ida	TEXT NOT NULL,
            fecha_vuelta	TEXT,
            metodo_pago	TEXT NOT NULL,
            PRIMARY KEY("id" AUTOINCREMENT)
            ''')

    messagebox.showinfo("BBDD", "Base creada")


def crear():

    if (opcion == 1):
        guardar_info1()
        guardar_info2()
        print("Metodo de pago: ", Metodo_pago)
        messagebox.showinfo("info", "Reserva exito")

        miConexion=sqlite3.connect("agencia.db")

        miCursor = miConexion.cursor()

        miCursor.execute("INSERT INTO RESERVACION VALUES(NULL, '" + nombre1.get() + 
            "','" + apellidoP1.get() + 
            "','" + apellidoM1.get() + 
            "','" + tlf1.get() + 
            "','" + destino_var.get() +
            "', '" + tipo_viaje +
            "','" + fecha_entry1.get() + 
            "','" + fecha_entry2.get() + 
            "','" + Metodo_pago + 
            "')")

        miConexion.commit()

        messagebox.showinfo("BBDD", "Registro insertado con éxito.")

    elif(opcion == 2):
        guardar_info1()
        guardar_info2()
        print("Metodo de pago: ", Metodo_pago)
        messagebox.showinfo("info", "Reserva exito")

        miConexion=sqlite3.connect("agencia.db")

        miCursor = miConexion.cursor()

     

        miCursor.execute("INSERT INTO RESERVACION VALUES(NULL, '" + nombre1.get() + 
            "','" + apellidoP1.get() + 
            "','" + apellidoM1.get() + 
            "','" + tlf1.get() + 
            "','" + destino_var.get() +
            "', '" + tipo_viaje +
            "','" + fecha_entry1.get() +    
            "','" + " NULL " + 
            "','" + Metodo_pago + 
            "')")

        miConexion.commit()

        messagebox.showinfo("BBDD", "Registro insertado con éxito.")




    





btn6 = tk.Button(formulario2, text="Confirmar esta \n Reservacion ", command=crear)
btn6.configure(fg="#000000", bg="#a2b5c5", font=("Arial", 12, "bold"))
btn6.grid(row=4, column=2, padx=5, pady=5)


#---    
ventana.mainloop()











""" 
las cosas se ponen en orden de como las llames 
configure() #parametros
config() #va hacer algo nuevo
siempre usar tk. para evitar confuciones
------------------------------------------------------------------
los frames son div
los label son cosas q se ponen dentro de cualquier cosa
los entry son para ingresar texto
------------------------------------------------------------------

#configuraciones basicas tk
ventana.geometry("600x900+X+Y") ultimos 2 digitos para coordenadas de spawn
ventana.minsize(x, x) minimo
ventana.maxsize(x, x) max
ventana.resizable(false, True) permite cpnfogurar el tabaño de los bordes
ventana.attributes("-alpha", x) transparencia

------------------------------------------------------------------
pasar una imagen png a icon porq solo admite icon:
from tkinter import PhotoImage --> #logo.png

icono = PhotoImage(file="icono.png")
ventana.iconphoto(False, icono)

------------------------------------------------------------------
para poner fream ("divs")
frame1 = tk.Frame(ventana)#donde va ir el frame
frame1.configure(width=x, height=x, bg="x", bd=x #border)
frame1.pack()#llamas al frame creado

frame2 = tk.Frame(frame1)#se pueden poner framews dentro de otros frames
frame2.configure(width=x, height=x, bg="x", bd=x #border)
frame2.pack()#llamas al frame creado

------------------------------------------------------------------
entry: para guardar lo metido en un entry, creamos un proceso q haga:
respuesta= nombre_entry.get()

para ingrsar contraseñas y q no se vea, con un config se puede hacer q se vea lo escrito
contraseña =tk.Entry(formulario, show="*").grid(row=1, column=1, padx=5, pady=5)

------------------------------------------------------------------

reloj:
import time

etiqueta= tk.Label(ventana, text=" hora:")
etiqueta.pack()
labelframe.pack() #llamar

def actualizar_hora():
    etiqueta.config(text=time.strftime(" Hora: %H:%M:%S"))
    ventana.after(1000, actualizar_hora)

actualizar_hora()


   




"""




