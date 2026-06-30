import tkinter as tk
from tkinter import *
import os
from tkinter import filedialog as fd
import random
from pygame import mixer
import time
from tkinter import font

global player
global Song_Length_Label
global Song_Playing_Label

player = tk.Tk()
player.title("Music Player")
player.geometry('1700x950')
player.configure(bg="red")
paused = False
    
def Import():
    global i
    song_name_full_path = fd.askopenfilenames(initialdir='/home/sciguy/Music')
    Song_List = list(song_name_full_path)
    i = 1
    for song in Song_List:
        Title_Song = song.split('/')[4]+" - "+song.split('/')[5]
        Song_list.insert(END,str(i)+") "+Title_Song)
        i = i + 1
    Song_List.sort()

def progress():
    duration = time.strftime("%M:%S",time.gmtime(mixer.music.get_pos()/1000))
    Progress_Label.config(text = "Progress: "+str(duration))
    player.after(1000,progress)
        
def Play():
    global playable_song
    song = Song_list.get(Song_list.curselection())
    path = '/home/sciguy/Music/'+song.split(None,1)[1]
    playable_song = path.replace(" - ","/")
    mixer.init()
    Title_Song = song.split(None,1)[1]
    Song_Title_Label = Label(player,text = "Song Titles",font=("Areil",25))
    song_length = mixer.Sound(playable_song).get_length()
    SONG_LENGTH = time.strftime('%M:%S',time.gmtime(int(song_length)))
    os.path.expanduser('~')
    mixer.music.load(playable_song)
    Song_list.selection_clear(0, END)
    mixer.music.play()
    Song_Playing_Label.config(text = "Playing: "+str(Title_Song))
    Song_Length_Label.config(text = "Song Length: "+str(SONG_LENGTH))
    duration = time.strftime("%M:%S",time.gmtime(mixer.music.get_pos()/1000))
    progress()

def Pause_Resume():
    global paused
    if not paused:
        mixer.music.pause()
        paused = True
    else:
        mixer.music.unpause()
        paused = False
        
def Delete():
    for j in Song_list.curselection():
        Song_list.delete(j)
    Song_List = Song_list.get(0,END)
    for song in Song_List:
        song = song.split(None,1)[1]
    New_Song_List = list(Song_List)
    for song in New_Song_List:
        SONGS = song.split(None,1)[1]
    Song_list.delete(0,END)
    i = Song_list.size() + 1
    for song in New_Song_List:
        song = song.split(None,1)[1]
        Song_list.insert(END,str(i)+") "+song)
        i = i + 1
    New_Song_List.sort()
    Song_Playing_Label.config(text = "Playing: ")
    Song_Length_Label.config(text = "Song Length: ")
    Progress_Label.config(text = "Progress: ")
    mixer.music.stop()
    
def Shuffle():
    global playable_song
    index = random.randint(0,Song_list.size()-1)
    song_index = Song_list.selection_set(index)
    song = Song_list.get(Song_list.curselection())
    Song_list.activate(index)
    path = '/home/sciguy/Music/'+song.split(None,1)[1]
    Title_Song = song.split(None,1)[1]
    playable_song = path.replace(" - ","/")
    mixer.init()
    Song_Title_Label = Label(player,text = "Song Titles",font=("Areil",25))
    song_length = mixer.Sound(playable_song).get_length()
    Song_Title_Label = Label(player,text = "Song Titles",font=("Areil",25))
    song_length = mixer.Sound(playable_song).get_length()
    SONG_LENGTH = time.strftime('%M:%S',time.gmtime(int(song_length)))
    os.path.expanduser('~')
    mixer.music.load(playable_song)
    Song_list.selection_clear(0, END)
    Song_Length_Label.config(text = "Song Length: "+str(SONG_LENGTH))
    Song_Playing_Label.config(text = "Playing: "+str(Title_Song))
    duration = time.strftime("%M:%S",time.gmtime(mixer.music.get_pos()/1000))
    mixer.music.play()
    progress()
        
def Clear():
    Song_list.delete(0,END)
    Song_Playing_Label.config(text = "Playing: ")
    Song_Length_Label.config(text = "Song Length: ")
    Progress_Label.config(text = "Progress: ")
    mixer.music.stop()
    
def Volume(volume):
    volume = Volume_Slider.get()
    mixer.music.set_volume(volume)
    
font_size = font.Font(size=20)

scroll_bar = Scrollbar(player,orient=VERTICAL)

Progress_Label = Label(player,text="Progress: ",font=("Areil",25),width=20,height=5,bg="red")
Progress_Label.place(x=250*player.winfo_reqwidth()/40,y=4*player.winfo_reqheight())

Volume_Slider = Scale(player,from_= 0,to = 100, orient='horizontal',length=1000, bg='green',fg='cyan',troughcolor='black',activebackground='brown',command=Volume)
Volume_Slider.place(x=45*player.winfo_reqwidth()/40,y=4.8*player.winfo_reqheight())

Song_list = Listbox(player,yscrollcommand = scroll_bar.set,width=int(0.627*player.winfo_reqwidth(),),height=int(0.0775*player.winfo_reqheight()),font=font_size)
Song_list.place(x=3*player.winfo_reqwidth()/40,y=1.55*player.winfo_reqheight())

scroll_bar.pack(side=RIGHT,fill=Y)
scroll_bar.config(command=Song_list.yview)

import_button = Button(player,text="Import",command=Import,width=int(player.winfo_reqwidth()/10),height=int(player.winfo_reqheight()/20),bg='blue')
import_button.place(x=22*player.winfo_reqwidth()/40,y=0.1*player.winfo_reqheight())

play_button = Button(player,text="Play",command=Play,width=int(player.winfo_reqwidth()/10),height=int(player.winfo_reqheight()/20),bg='blue')
play_button.place(x=94*player.winfo_reqwidth()/50,y=0.1*player.winfo_reqheight())

pause_resume_button = Button(player,text="Pause/Resume",command=Pause_Resume,width=int(player.winfo_reqwidth()/10),height=int(player.winfo_reqheight()/20),bg='blue')
pause_resume_button.place(x=166*player.winfo_reqwidth()/50,y=0.1*player.winfo_reqheight())

delete_button = Button(player,text="Delete",command=Delete,width=int(player.winfo_reqwidth()/10),height=int(player.winfo_reqheight()/20),bg='blue')
delete_button.place(x=238*player.winfo_reqwidth()/50,y=0.1*player.winfo_reqheight())

shuffle_button = Button(player,text="Shuffle",command=Shuffle,width=int(player.winfo_reqwidth()/10),height=int(player.winfo_reqheight()/20),bg='blue')
shuffle_button.place(x=310*player.winfo_reqwidth()/50,y=0.1*player.winfo_reqheight())

clear_button = Button(player,text="Clear List",command=Clear,width=int(player.winfo_reqwidth()/10),height=int(player.winfo_reqheight()/20),bg='blue')
clear_button.place(x=382*player.winfo_reqwidth()/50,y=0.1*player.winfo_reqheight())

Song_Title_Label = Label(player,text = "Song Titles",font=("Areil",25),bg="red")
Song_Title_Label.place(x=166*player.winfo_reqwidth()/40,y=1.175*player.winfo_reqheight())

Song_Length_Label = Label(player,text = "Song Length: ",font=("Areil",25),bg="red")
Song_Length_Label.place(x=265*player.winfo_reqwidth()/40,y=4.8*player.winfo_reqheight())

Song_Playing_Label = Label(player,text = "Playing: ",font=("Areil",25),bg="red")
Song_Playing_Label.place(x=18*player.winfo_reqwidth()/40,y=4.45*player.winfo_reqheight())

Volume_Label = Label(player,text = "Volume: ", font=("Areil",25),bg="red")
Volume_Label.place(x=13*player.winfo_reqwidth()/40,y=4.8*player.winfo_reqheight())

player.mainloop()
