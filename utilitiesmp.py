import warnings
warnings.filterwarnings("ignore")
import os
os.environ["PYGAME_HIDE_SUPPORT_PROMPT"] = "1"
import pygame as p
import files as f

is_playing = False
is_paused = False
p.mixer.init(frequency=48000, size=-16, channels=2, buffer=512)
fs = f.files()
fs.select_music_dir()
allpath , allname = fs.get_filepaths() , fs.get_filenames()

def audio_pause():
    global is_paused,is_playing 
    if is_playing and not is_paused:
        p.mixer.music.pause()
        is_playing = False
        is_paused = True

def audio_play():
    global is_paused,is_playing 
    if is_paused and not is_playing:
        p.mixer.music.unpause()
        is_paused = False
        is_playing = True
        
def m_player(path,ch):
    global is_playing
    p.mixer.music.stop()
    p.mixer.music.load(path[ch])
    p.mixer.music.play()
    is_playing = True

def view_list(lst):
    for n in range(len(lst)):
        print("\n",n+1,". ",lst[n])    
    
def choiceplayer(lst,pathlist):
    nm=int(input("\nENTER YOUR CHOICE IN NO:"))
    m_player(pathlist,nm-1)
    import screenmp as smp
    smp.ui.write(lst[nm-1])

def switchbox(lt,plist):
    view_list(lt)
    while(True):  
        choiceplayer(lst = lt,pathlist = plist)
        print("PRESS (y+enter) TO CONTINUE / (n+enter) FOR MAIN MENU")
        y = input("CONTINUE/MAIN MENU?:")
        if  y.lower() not in ["y","yes","true","sure","absolutely","continue","1"]:
            print("\n",5*"*\t")
            break

def formatted_menu():
        v = "============================================================================================"
        print(" "+v,"\n\t\t\t\t    SPATIAL MATRICES 0.1\n",v,
              "\n\t\tMAIN MENU\n","\t\t==== ====",
              "\n 1.ALL SONGS\n","2.EXIT\n")
        x = int(input("ENTER YOUR CHOICE (IN NUM):"))
        print(v)
        return x

def begin_function():
    while(True):      
        lan=formatted_menu()
        if lan == 1:
            switchbox(lt = allname,plist = allpath)
        elif lan == 2:
            print("\nThank you " + "<3  "  +  " have a nice day!")
            break
        else:
            print("please enter a proper choice")
            continue