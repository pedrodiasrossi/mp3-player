from tkinter import filedialog
from PIL import ImageTk
import PIL.Image
from tkinter import *
import pygame 
import os
#root -> basicamente a janela que ira abrir

#inicializa o programa
root = Tk()

#da um titulo a janela
root.title('Music player')

#da um tamanho para a janela
root.geometry("500x300")

#inicializa o mixer do pygame -> para tocar audio
pygame.mixer.init()

#adiciona o menu em cima
menubar = Menu(root)
root.config(menu=menubar)

musicas = []
musica_atual = ""
pausado = False

def adiciona_musica():
    global musica_atual

    global musica_atual
    musicas.clear()
    lista_musicas.delete(0, END)  # limpa a lista na interface

    #abre a janela para escolher a pasta das músicas
    root.directory = filedialog.askdirectory()

    #tira o "mp3"do nome da musica
    for song in os.listdir(root.directory):
        name, ext = os.path.splitext(song)
        if ext == '.mp3':
            musicas.append(song)


    for song in musicas:
        lista_musicas.insert("end", song)  # cuidado! isso sobrescreve a própria lista

    lista_musicas.selection_set(0)
    musica_atual= musicas[lista_musicas.curselection()[0]]

def toca_musica():
    global musica_atual, pausado

    if not pausado:
        pygame.mixer.music.load(os.path.join(root.directory, musica_atual))
        pygame.mixer.music.play()
    else:
        pygame.mixer.music.unpause()
        pausado = False

def pausa_musica():
    global pausado 
    pygame.mixer.music.pause()
    pausado = True

def prox_musica():
    global musica_atual, pausado

    try:
        lista_musicas.selection_clear(0, END)
        lista_musicas.selection_set(musicas.index(musica_atual) + 1)
        musica_atual = musicas[lista_musicas.curselection()[0]]
        toca_musica()
    except: #previne erro
        pass

def volta_musica():
    
    try:
        lista_musicas.selection_clear(0, END)
        lista_musicas.selection_set(musicas.index(musica_atual) - 1)
        musica_atual = musicas[lista_musicas.curselection()[0]]
        toca_musica()
    except:
        pass

#botão para carregar as músicas
organise_menu = Menu(menubar, tearoff=False)
organise_menu.add_command(label='Selecione a pasta', command=adiciona_musica)
menubar.add_cascade(label='Musica', menu=organise_menu)

#tela preta que mostra as músicas
lista_musicas = Listbox(root, bg="black", fg="white", width=100, height=15)
lista_musicas.pack()

# Carregando e redimensionando as imagens
play_img = PIL.Image.open("play.png").resize((30, 30))
pause_img = PIL.Image.open("pause.png").resize((30, 30))
next_img = PIL.Image.open("proximo.png").resize((30, 30))
prev_img = PIL.Image.open("volta.png").resize((30, 30))

# Convertendo para PhotoImage (usado no Tkinter)
play_btn_image = ImageTk.PhotoImage(play_img)
pause_btn_image = ImageTk.PhotoImage(pause_img)
next_btn_image = ImageTk.PhotoImage(next_img)
prev_btn_image = ImageTk.PhotoImage(prev_img)


control_frame=Frame(root)
control_frame.pack()

#seta os botões e da as funções
play_btn=Button(control_frame, image=play_btn_image, borderwidth=0, command=toca_musica)
pause_btn=Button(control_frame, image=pause_btn_image, borderwidth=0, command=pausa_musica)
next_btn=Button(control_frame, image=next_btn_image, borderwidth=0, command=prox_musica)
prev_btn=Button(control_frame, image=prev_btn_image, borderwidth=0, command=volta_musica)

#define a ordem dos botões
play_btn.grid(row=0, column=2, padx=7, pady=10)
pause_btn.grid(row=0, column=1, padx=7, pady=10)
next_btn.grid(row=0, column=3, padx=7, pady=10)
prev_btn.grid(row=0, column=0, padx=7, pady=10)

#quando essa linha é lida, o programa começa
root.mainloop()