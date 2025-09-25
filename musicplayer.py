import pygame as py
from tkinter import * 
from tkinter import filedialog
import tkinter as tk
import pygame.mixer
pygame.mixer.init()
root=tk.Tk()
root.geometry("700x480")
root.title("Music Player")
title_label=Label(text="D4 Music Player",font=("comicsansms",20,"bold"))
title_label1=Label(text="Follow my ig-@imd4._")
title_label.grid(row=0, column=0, columnspan=5, pady=10)
title_label1.grid(row=2, column=0, columnspan=5, sticky="w")
file_path=""
playlist=[]
current_index=-1
def browse_file():
    global file_path,current_index
    file_path=filedialog.askopenfilename(title="Select a song",filetypes=[("Audio Files","*.mp3 *.wav *.ogg"),("All Files","*.*")])
    if file_path:
        playlist.append(file_path)
        current_index=len(playlist)-1
        print("Selected file",file_path)
def play():
    if file_path:
        pygame.mixer.music.load(file_path)
        pygame.mixer.music.play()
        print("Playing Music")
    else:
        print("Select a music first!.")
def pause():
    pygame.mixer.music.pause()
    print("Music paused")
def stop():
    pygame.mixer.music.stop()
    print("Music Stopped")
def next_song():
    global current_index
    if playlist and current_index>=0:
        current_index=(current_index+1)%len(playlist)
        pygame.mixer.music.load(playlist[current_index])
        pygame.mixer.music.play()
        print("Playing next music",playlist[current_index])
    else:
        print("playlist empty!")
browse_btn=tk.Button(root,text="Browse songs",command=browse_file)
stop_btn=tk.Button(root,text="Stop",command=stop)
play_btn=tk.Button(root,text="Play",command=play)
pause_btn=tk.Button(root,text="Pause",command=pause)
next_btn=tk.Button(root,text="Next",command=next_song)
browse_btn.grid(row=10, column=0, padx=10, pady=10)
play_btn.grid(row=10, column=1, padx=10, pady=10)
pause_btn.grid(row=10, column=2, padx=10, pady=10)
stop_btn.grid(row=10, column=3, padx=10, pady=10)
next_btn.grid(row=10, column=4, padx=10, pady=10)

root.mainloop()
