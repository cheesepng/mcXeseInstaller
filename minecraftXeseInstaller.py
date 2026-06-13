
from tkinter import *
from tkinter import messagebox
import requests
import os
import sys

def resource_path(destination):
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")

    return os.path.join(base_path, destination)

user = os.environ.get('USERNAME')

# Installar minecraft + mods
def click1():
    
    path = f"C:\\Users\\{user}\\Desktop\\Minecraft Legacy Launcher.zip"
    url = "https://cold2.gofile.io/download/web/5dc5dac5-2298-4737-a093-58e77ee84774/LegacyLauncher_portable.zip"
    
    response = requests.get(url, stream=True)
    totalSize = int(response.headers.get('content-length', 0))
    progress = 0

    main_window.destroy()
    messagebox.showinfo(title="Xese Minecraft Installer",message="""descargando minecraft + mods, esto puede tardar varios minutos
Haz click en aceptar para comenzar la descarga.""")


    if response.status_code != 200:
        messagebox.showerror(title="Error",message=f"La descarga fallo. codigo de error:{response.status_code}")

    with open(path, 'wb') as file:
        for chunk in response.iter_content(chunk_size=1024):
            progress += len(chunk)
            print(f"\r{int(progress/1000000)} MB / {int(totalSize/1000000)} MB | {int(((progress/1000000)*100)/(totalSize/1000000))}% Completed",end="")
            file.write(chunk)
            
    messagebox.showinfo(title="Exito puto",message="El minecraft deberia estar comprimido en el escritorio, solo debes extraerlo y jugar.")

# Installa pack de mods comprimido
def click2():

    path = f"C:\\Users\\{user}\\Desktop\\Deodorant Surroundings Modpack.zip"
    url = "https://store3.gofile.io/download/web/5c62160c-663c-49b9-b867-66d08c2e8225/serverModpack.zip"
    
    response = requests.get(url, stream=True)
    totalSize = int(response.headers.get('content-length', 0))
    progress = 0

    main_window.destroy()
    messagebox.showinfo(title="Xese Minecraft Installer",message="""descargando mods....
Haz click en aceptar para comenzar la descarga.""")


    if response.status_code != 200:
        messagebox.showerror(title="Error",message=f"La descarga fallo. codigo de error:{response.status_code}")
    
    with open(path, 'wb') as file:
        for chunk in response.iter_content(chunk_size=1024):
            progress += len(chunk)
            print(f"\r{int(progress/1000000)} MB / {int(totalSize/1000000)} MB | {int(((progress/1000000)*100)/(totalSize/1000000))}% Completed",end="")
            file.write(chunk)

    messagebox.showinfo(title="Exito puto",message="Los mods deberian estar en el escritorio.")


main_window = Tk()

main_window.title("Xese Minecraft Installer")
main_window.resizable(False,False)

icon = PhotoImage(file=resource_path("xeseLogo.png"))
main_window.iconphoto(False,icon)

frame = Frame(main_window,bd=30)
frame.pack()

intro = Label(frame,text="*** BIENVENIDO AL INSTALADOR DE MINECRAFT DE XESEPNG ***",fg='white',bg='black',bd=3,relief=SUNKEN)
intro.pack()

description = Label(frame,text="""les tienen que andar creando un software paque se metan al server...
Este instalador descarga una version pirata de miencraft,
si tienes cuenta de minecraft no te servira.

Elige una opcion""")
description.pack(pady=5)

packButton = Button(frame,text="Instalar Minecraft + Mods",command=click1)
packButton.pack(side=LEFT,pady=5)

modsButton = Button(frame,text="Instalar solo Mods",command=click2)
modsButton.pack(side=RIGHT,pady=5)

main_window.mainloop()