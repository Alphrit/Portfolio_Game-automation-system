import pygetwindow as gw
import pyautogui
import random
import time
from PIL import ImageGrab
import keyboard
import os
import pygame
import math
import subprocess
import sys
import threading
from pynput.mouse import Listener

pyautogui.FAILSAFE = False 

def stop_program():
    os._exit(0)

keyboard.add_hotkey('p', stop_program)

blue = (84, 187, 255) 
red = (232, 77, 77) 
cleared = (255, 79, 79) 
brown = (98, 87, 72) 
A_color = (23, 179, 196) 
S_color = (198, 11, 185) 
L_color = (227, 40, 44) 
mainscreenbrown = (102, 82, 54) 

def on_click(x, y, button, pressed):
    if pressed:
        game_window = windows[0]
        if game_window:
            
            if not (game_window.left <= x <= game_window.right and game_window.top <= y <= game_window.bottom):
                
                time.sleep(0.4)
                
                game_window.activate()


def monitor_mouse_clicks():
    with Listener(on_click=on_click) as listener:
        listener.join()

def click(hr) : 
    pyautogui.moveTo(random.uniform(hr[0], hr[2]), random.uniform(hr[1], hr[3]))
    pyautogui.doubleClick()

def generalclick(hr) : 
    pyautogui.moveTo(random.uniform(hr[0], hr[2]), random.uniform(hr[1], hr[3]))
    pyautogui.click()

def press(hr): 
    pyautogui.press(hr)
    delay(0.001, 0.002)
    pyautogui.press(hr)

def delay(minimum, maximum): 
    delay = random.uniform(minimum, maximum)
    time.sleep(delay)

def check_color_at_position(position): 
    x, y = position
    screen = ImageGrab.grab(bbox=(x, y, x+1, y+1))  
    color = screen.getpixel((0, 0))  
    return color

def is_similar_to(her, color, t): 
    return all(abs(her[i] - color[i]) <= t for i in range(3))


def start(): 
        pyautogui.press('v') 
        delay(0.2, 0.3)
        
        pyautogui.press('v') 
        delay(0.05, 0.1)

        pyautogui.press('space') 
        delay(0.15, 0.2)


def start_dragonhunt():
    start() 
    delay(0.5, 0.6) 

    
    color_at_prevent_macro = check_color_at_position(prevent_macro) 
    mecro_prevent = is_similar_to(color_at_prevent_macro, brown, 2) 
    if mecro_prevent: 
        subprocess.run(['python', 'C:/Visual_Studio_Code/GrowCastle/Prevent_macro.py']) 
        delay(0.1, 0.2)
        color_at_prevent_macro = check_color_at_position(prevent_macro)
        mecro_prevent = is_similar_to(color_at_prevent_macro, brown, 2) 
        if mecro_prevent: 
            print("매크로 파훼 실패")
            pygame.init()
            pygame.mixer.init()
            pygame.mixer.music.load('C:/Visual_Studio_Code/GrowCastle/EnderDragonDie.mp3') 
            pygame.mixer.music.play()
            while pygame.mixer.music.get_busy():
                pygame.time.Clock().tick(10) 
            sys.exit(0) 
        else: 
            monitor_heroes() 
            delay(0.2, 0.25)
            start_dragonhunt() 
    else: 
        monitor_heroes() 
        delay(0.2, 0.25)
        start_dragonhunt() 

def monitor_heroes(): 
    global hero1skill, hero2skill, hero3skill, hero4skill, hero5skill, hero6skill, hero7skill, hero8skill, hero9skill, hero10skill, hero11skill, hero12skill, villagearcher1skill, villagearcher2skill, hpdanger, dragonhp0, mainscreen
    while True: 
        color_at_hero1s = check_color_at_position(hero1s) 
        color_at_hero2s = check_color_at_position(hero2s) 
        color_at_hero3s = check_color_at_position(hero3s)
        color_at_hero4s = check_color_at_position(hero4s)
        color_at_hero5s = check_color_at_position(hero5s)
        color_at_hero6s = check_color_at_position(hero6s)
        color_at_hero7s = check_color_at_position(hero7s)
        color_at_hero8s = check_color_at_position(hero8s)
        color_at_hero9s = check_color_at_position(hero9s)
        color_at_hero10s = check_color_at_position(hero10s)
        color_at_hero11s = check_color_at_position(hero11s)
        color_at_hero12s = check_color_at_position(hero12s)
        color_at_villagearcher1s = check_color_at_position(villagearcher1s)
        color_at_villagearcher2s = check_color_at_position(villagearcher2s)
        color_at_hpdanger = check_color_at_position(hpdanger)  
        color_at_dragonhp0 = check_color_at_position(dragonhp0) 
        color_at_mainscreen = check_color_at_position(mainscreen) 

        hero1skill = is_similar_to(color_at_hero1s, blue, 20) 
        hero2skill = is_similar_to(color_at_hero2s, blue, 20) 
        hero3skill = is_similar_to(color_at_hero3s, blue, 20)
        hero4skill = is_similar_to(color_at_hero4s, blue, 20)
        hero5skill = is_similar_to(color_at_hero5s, blue, 20)
        hero6skill = is_similar_to(color_at_hero6s, blue, 20)
        hero7skill = is_similar_to(color_at_hero7s, blue, 20)
        hero8skill = is_similar_to(color_at_hero8s, blue, 20)
        hero9skill = is_similar_to(color_at_hero9s, blue, 20)
        hero10skill = is_similar_to(color_at_hero10s, blue, 20)
        hero11skill = is_similar_to(color_at_hero11s, blue, 20)
        hero12skill = is_similar_to(color_at_hero12s, blue, 20)
        villagearcher1skill = is_similar_to(color_at_villagearcher1s, blue, 20)
        villagearcher2skill = is_similar_to(color_at_villagearcher2s, blue, 20)
        hpfull = is_similar_to(color_at_hpdanger, red, 20) 
        dragondie = is_similar_to(color_at_dragonhp0, cleared, 1) 
        defeat = is_similar_to(color_at_mainscreen, mainscreenbrown, 10) 
        if defeat: 
            start_dragonhunt() 
        if dragondie: 
            receive_compensation() 

        
        if hero10skill and not hpfull: 
            press('z') 
            delay(0.001, 0.002)

        color_at_dragonhp0 = check_color_at_position(dragonhp0)
        dragondie = is_similar_to(color_at_dragonhp0, cleared, 1) 

        if defeat: 
            start_dragonhunt() 
        if dragondie :  
            receive_compensation() 

        
        if hero6skill: 
            press('q') 
            delay(0.002, 0.003)

        color_at_dragonhp0 = check_color_at_position(dragonhp0)
        dragondie = is_similar_to(color_at_dragonhp0, cleared, 1)

        if defeat:
            start_dragonhunt()
        if dragondie :
            receive_compensation()


        
        if hero1skill and hero2skill and hero3skill: 
            
            press('3') 
            delay(0.001, 0.002)

            color_at_dragonhp0 = check_color_at_position(dragonhp0)
            dragondie = is_similar_to(color_at_dragonhp0, cleared, 1)

            if defeat:
                start_dragonhunt()
            if dragondie :
                receive_compensation()

            press('2') 
            delay(0.001, 0.002)

            color_at_dragonhp0 = check_color_at_position(dragonhp0)
            dragondie = is_similar_to(color_at_dragonhp0, cleared, 1)

            if defeat:
                start_dragonhunt()
            if dragondie :
                receive_compensation()


            press('1') 
            delay(0.002, 0.005)

            color_at_dragonhp0 = check_color_at_position(dragonhp0)
            dragondie = is_similar_to(color_at_dragonhp0, cleared, 1)

            if defeat:
                start_dragonhunt()
            if dragondie :
                receive_compensation()

        
        if hero7skill and hero8skill and hero9skill: 
            press('a') 
            delay(0.001, 0.002)

            color_at_dragonhp0 = check_color_at_position(dragonhp0)
            dragondie = is_similar_to(color_at_dragonhp0, cleared, 1)

            if defeat:
                start_dragonhunt()
            if dragondie :
                receive_compensation()

            press('s') 
            delay(0.001, 0.002)

            color_at_dragonhp0 = check_color_at_position(dragonhp0)
            dragondie = is_similar_to(color_at_dragonhp0, cleared, 1)

            if defeat:
                start_dragonhunt()
            if dragondie :
                receive_compensation()


            press('d') 
            delay(0.001, 0.002)

            if defeat:
                start_dragonhunt()
            if dragondie :
                receive_compensation()

            color_at_dragonhp0 = check_color_at_position(dragonhp0)
            dragondie = is_similar_to(color_at_dragonhp0, cleared, 1)

            if defeat:
                start_dragonhunt()
            if dragondie :
                receive_compensation()


        
        if hero6skill: 
            press('e') 
            delay(0.001, 0.002)
            if defeat:
                start_dragonhunt()
            if dragondie :
                receive_compensation()

            color_at_dragonhp0 = check_color_at_position(dragonhp0)
            dragondie = is_similar_to(color_at_dragonhp0, cleared, 1)
            if defeat:
                start_dragonhunt()
            if dragondie :
                receive_compensation()

        
        if not hero2skill and not hero4skill and not hero9skill and hero5skill: 
            press('w') 
            delay(0.002, 0.003)

            color_at_dragonhp0 = check_color_at_position(dragonhp0)
            dragondie = is_similar_to(color_at_dragonhp0, cleared, 1)
            if defeat:
                start_dragonhunt()
            if dragondie :
                receive_compensation()

        
        if villagearcher1skill and villagearcher2skill: 
            press('4')
            delay(0.001, 0.002)
            press('5')
            delay(0.001, 0.002)

        color_at_dragonhp0 = check_color_at_position(dragonhp0)
        dragondie = is_similar_to(color_at_dragonhp0, cleared, 1)
        if defeat:
            start_dragonhunt()
        if dragondie :
            receive_compensation()

        delay(0.01, 0.02)  



def receive_compensation(): 
    time.sleep(2.5)
    while True: 
        color_at_resultcall = check_color_at_position(resultcall)
        if is_similar_to(color_at_resultcall, brown, 1): 
            delay(0.4, 0.5)
            color_at_rating = check_color_at_position(rating) 
            if is_similar_to(color_at_rating, A_color, 20): 
                pyautogui.press('n') 
                delay(0.1, 0.2)
                pyautogui.press('n') 
            else : 
                pyautogui.press('m') 
            
            delay(0.2, 0.3)
            start_dragonhunt() 


window = pyautogui.getActiveWindow()

window_title = 'NoxPlayer' 


windows = gw.getWindowsWithTitle(window_title)


if windows: 
    window = windows[0]
    

    hero1 = (((window.width)*0.2053)+window.left, 
             ((window.height)*0.1406)+window.top, 
             ((window.width)*0.2364)+window.left, 
             ((window.height)*0.2039)+window.top) 
    
    hero1s = ((hero1[0]+hero1[2])/2, 
              hero1[1]-(window.height)*0.016) 
    hero1skill = True 

    hero2 = (((window.width)*0.2707)+window.left, 
             hero1[1], 
             ((window.width)*0.2966)+window.left, 
             hero1[3])  
    
    hero2s = ((hero2[0]+hero2[2])/2, 
              hero1s[1])  
    hero2skill = True  

    hero3 = (((window.width)*0.3289)+window.left, 
             hero1[1], 
             ((window.width)*0.3583)+window.left, 
             hero1[3])
    
    hero3s = ((hero3[0]+hero3[2])/2, 
              hero1s[1])
    hero3skill = True


    hero4 = (hero1[0], 
            ((window.height)*0.2636)+window.top, 
             hero1[2], 
            ((window.height)*0.3374)+window.top)

    hero4s = ((hero4[0]+hero4[2])/2, 
              hero4[1]-(window.height)*0.017)
    hero4skill = True


    hero5 = (hero2[0], 
             hero4[1], 
             hero2[2], 
             hero4[3])
    
    hero5s = ((hero5[0]+hero5[2])/2, 
              hero4s[1])
    hero5skill = True

    hero6 = (hero3[0], 
             hero4[1], 
             hero3[2], 
             hero4[3])

    hero6s = ((hero6[0]+hero6[2])/2, 
              hero4s[1])
    hero6skill = True

    hero7 = (hero1[0], 
            ((window.height)*0.3869)+window.top, 
             hero1[2], 
            ((window.height)*0.4569)+window.top)
    
    hero7s = ((hero7[0]+hero7[2])/2, 
              hero7[1]-(window.height)*0.016)
    hero7skill = True

    hero8 = (hero2[0], 
             hero7[1], 
             hero2[2], 
             hero7[3])
    
    hero8s = ((hero8[0]+hero8[2])/2, 
              hero7s[1])
    hero8skill = True

    hero9 = (hero3[0], 
             hero7[1], 
             hero3[2], 
             hero7[3])
    
    hero9s = ((hero9[0]+hero9[2])/2, 
              hero7s[1])
    hero9skill = True


    hero10 = (hero1[0], 
            ((window.height)*0.5088)+window.top, 
             hero1[2], 
            ((window.height)*0.5676)+window.top)
    
    hero10s = ((hero10[0]+hero10[2])/2, 
              hero10[1]-(window.height)*0.016)
    hero10skill = True

    hero11 = (hero2[0], 
             hero10[1], 
             hero2[2], 
             hero10[3])
    
    hero11s = ((hero11[0]+hero11[2])/2, 
              hero10s[1])
    hero11skill = True

    hero12 = (hero3[0], 
             hero10[1], 
             hero3[2], 
             hero10[3])
    
    hero12s = ((hero12[0]+hero12[2])/2, 
              hero10s[1])
    hero12skill = True

    villagearcher1 = (((window.width)*0.0846)+window.left, 
                     ((window.height)*0.5472)+window.top, 
                     ((window.width)*0.1206)+window.left, 
                     ((window.height)*0.6132)+window.top)
    
    villagearcher1s = ((villagearcher1[0]+villagearcher1[2])/2, 
                        villagearcher1[1]-(window.height)*0.016)
    villagearcher1skill = True

    villagearcher2 = (villagearcher1[0], 
                     ((window.height)*0.7012)+window.top, 
                     villagearcher1[2], 
                     ((window.height)*0.7635)+window.top)

    villagearcher2s = ((villagearcher2[0]+villagearcher2[2])/2, 
                        villagearcher2[1]-(window.height)*0.016)
    villagearcher2skill = True

    ent = (((window.width)*0.4482)+window.left, 
             ((window.height)*0.3342)+window.top, 
             ((window.width)*0.4825)+window.left, 
             ((window.height)*0.3343)+window.top) 

    ent5 = (((window.width)*0.44)+window.left, 
             ((window.height)*0.37)+window.top, 
             ((window.width)*0.48)+window.left, 
             ((window.height)*0.45)+window.top) 

    battle = (((window.width)*0.65)+window.left, 
             ((window.height)*0.82)+window.top, 
             ((window.width)*0.72)+window.left, 
             ((window.height)*0.90)+window.top) 

    hpdanger = (((window.width)*0.5787)+window.left, 
            ((window.height)*0.08)+window.top) 

    resultcall = (((window.width)*0.515)+window.left, 
            ((window.height)*0.655)+window.top) 

    receive = (((window.width)*0.583)+window.left, 
            ((window.height)*0.661)+window.top, 
            ((window.width)*0.584)+window.left, 
            ((window.height)*0.662)+window.top) 

    dragonhp0 = (((window.width)*0.4761)+window.left, 
            ((window.height)*0.2107)+window.top) 
    
    prevent_macro = (((window.width)*0.3761)+window.left, 
            ((window.height)*0.7507)+window.top) 
    
    rating = (((window.width)*0.4296)+window.left, 
            ((window.height)*0.6532)+window.top) 

    ingredient = (((window.width)*0.4036)+window.left, 
            ((window.height)*0.6415)+window.top, 
            ((window.width)*0.4513)+window.left, 
            ((window.height)*0.7012)+window.top) 

    mainscreen = (((window.width)*0.6081)+window.left, 
            ((window.height)*0.4727)+window.top) 

    
    mouse_thread = threading.Thread(target=monitor_mouse_clicks)
    mouse_thread.daemon = True  
    mouse_thread.start() 

    window.activate() 
    start_dragonhunt() 
else:
    print(f"{window_title} 창을 키고 해당 프로그램을 실행해주세요.") 