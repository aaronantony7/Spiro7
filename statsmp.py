##  SPATIAL MATRICES -- V:0.1


##  DRIVEN OUT OF CURIOSITY AND PASSION FOR MUSIC, I HAVE DEVELOPED A MUSIC PLAYER USING PYTHON AND PYGAME MODULE.
##  THE MUSIC PLAYER WAS DESIGNED AS A TERMINAL BASED APPLICATION TO PLAY SONGS IN SYSTEM WITHOUT ANY PRE INSTALLED MUSIC APPLICATIONS.
##  IT WILL BE UPDATED TO A EMBEDDABLE GUI APPLICATION IN FUTURE VERSIONS.
##  GUI MODULE STABLE VERSIONS WILL BE AVAILABLE SOON
##  APP WILL BE CREATED IN TKINTER(ENGINE:C) FOR V:1 
##                      -- -- -- THANK YOU -- -- --


##  VERSION UPDATE TO -- V:0.2 -- (IN FUTURE)
    ##  UPDATE: LIST TO DICTIONARY TYPE
    ##  UPDATE: MODULAR DIVISION FOR COMPACTABILITY
    ##  UPDATE: SHUFFLE AND PLAY BUTTON 
    ##  UPDATE: SCREEN SETUP WITH NECESSARY BUTTONS FOR AUDIO CONTROL
    ##  UPDATE: A SMALL AUDIO CONSOLE 


##  OUTLINE : A MUSIC PLAYER USING WHILE LOOP WITH VERY LIMITED FEATURES
##  FEATURES : 48000Hz/16-BIT STEREO OUTPUT, NO PRE-INSTALLED MUSIC APPLICATION REQUIRED
##  REQUIREMENTS: PYTHON 3.10+, PYGAME 2.6+, SDL 2.28 (AUTOMATICALLY INSTALLED WITH PYGAME)
##  STATS : NO BUGS IDENTIFIED - ALL SONGS VERIFIED - BASIC STRUCTURE INTACT
##  V:0.1 - 15/06/2026 //
##  statsmp.version() -- view version


##======================================
## for windows:                        =                  
##      bash:                          =
##          pip install pygame         =
##======================================


##  15/06/2026
    ##  FIRST EXECUTION SUCCESSFUL
    ##  ALL OUTPUTS ARE VERIFIED 
    ##  PRIMARY STRUCTURE IS INTACT
    ##  MODULAR DIVISION SUCCESSFUL


##  16/06/26
    ##  DESIGN IMPROVEMENT IN PROGRESS
    ##  NEW COMMANDS ADDED IN PROGRESS


##  ____________________________________
##  ||             AUTHOR             ||
##  ||                                ||
##  ||  retrophile.aaronnn  @ IG      ||
##  ||  aaronantony7        @ GITHUB  ||
##  ||  aaronantony7        @ PyPI    ||
##  ||                                ||                       
##  ||               ***              ||
##  ------------------------------------

##  ======================================= ======================================= * * * ======================================= ======================================= ##

import os
os.environ["PYGAME_HIDE_SUPPORT_PROMPT"] = "1"
import warnings 
warnings.filterwarnings("ignore")
import pygame

def version():
    vs = {
          "name":"SPATIAL MATRICES",
          "version":"0.1",
          "requirements":"pygame:2.6,SDL 2.28(automated through pygame), python:3.10+",
          "pygame":pygame.version.ver,
          "SDL":pygame.get_sdl_version(),
          "status":"all good"
          }
    print(vs)
