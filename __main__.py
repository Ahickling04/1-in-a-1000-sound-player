import json
import vlc
import time
import random
import tkinter as tk

appStatus = 0
player = vlc.MediaPlayer()

def getVolume(player):
    volume = vlc.libvlc_audio_get_volume(player)
    return volume

def importFile():
    with open('file.json', 'r') as file_variable:
        file_content = json.load(file_variable)
        file_path = file_content['file_path']
        return file_path

def playScript():
    
    appStatus = 1
    
    print("Script started. Waiting for trigger...")

    while appStatus == 1:
        #Check if the player is currently playing
        if player.is_playing():
            # If a song is playing, do nothing and wait
            time.sleep(1) 
            continue
        
        #Logic to start a song
        if random.randint(1, 1000) == 500: 
            media_path = importFile()
            media = vlc.Media(media_path)
            player.set_media(media)
            
            player.play()
            print(f"Playing: {media_path}")
        
        #so we don't max out the cpu (did it before not fun)
        time.sleep(0.1)

def stopScript():
    appStatus = 0
    print("Script Stopped")

volume=getVolume(player)

root = tk.Tk()
root.title("Random Player")
root.geometry('800x600+50+50')

open_button = tk.Button(root, text="Play the File", command=playScript)
open_button.pack(padx=20, pady=20)
open_button = tk.Button(root, text="Stop the script", command=stopScript)
open_button.pack(padx=20, pady=20)

# volume_text = tk.Text(root, text=f"Volume is {volume}")
# volume_text.pack()

# volume_slider = tk.Scale(root, from_= 0, to=100, orient="horizontal")
# volume_slider.pack()


root.mainloop()
