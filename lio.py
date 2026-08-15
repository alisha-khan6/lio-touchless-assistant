import cv2 as cv
import numpy as np
import mediapipe as mp
import pyautogui as pt
import time
import webbrowser as wb # we can use this to open any link from browser using this library
import keyboard as k
import pygame as p
import os
import random
from ctypes import cast, POINTER
from comtypes import CLSCTX_ALL
from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume
import screen_brightness_control as sbc
import speech_recognition as sr
import threading

capture = cv.VideoCapture(0,cv.CAP_DSHOW)
hands = mp.solutions.hands.Hands()   #This line does NOT detect hands yet.It only creates a hand detector object.
mp_draw = mp.solutions.drawing_utils  

print(pt.size()) #gives pc width and height

prev_x = 0 
prev_y = 0
prev_scroll_y = 0

alpha = 0.2
clicked = False
screenshot_taken = False
screenshot_start = None
message = 0 
show_time = False

music_triggered = False
song_loaded = False
music_playing = False
p.mixer.init()
songs = os.listdir("music")
message_1 = 0
show_start = None

# draw_gesture = False
draw_triggered = False
drawing_mode = False
c = True
draw_prev_x = None
draw_prev_y = None
mp_draw = mp.solutions.drawing_utils      
canvas = np.zeros((480, 640, 3), dtype=np.uint8)
draw_start_time = None

volume_mode = False
volume_triggered = False
volume_level = 0.5

bright_mode = False
bright_triggered = False
brightness_percent = 50

device = AudioUtilities.GetSpeakers()

volume = device.EndpointVolume

volume.SetMasterVolumeLevelScalar(0.5, None)

display_volume = 0 
bright_start_time = None

recognizer = sr.Recognizer()

# voice scroll 
voice_scroll = False 
scroll_direction = None 
waiting_for_command = False
voice_cursor = False 
cursor_direction = None 
cursor_speed = 8

music = False
def voice_assistant():
    global voice_scroll, scroll_direction ,waiting_for_command 
    global voice_cursor , cursor_direction
    global canvas , music
    print("Voice thread started")
    while True:
        try:
            command = listen() 
            command = command.replace("top", "stop").replace("stock", "stop").replace("school", "scroll")
            command = command.replace("movie", "move").replace("new", "lio").replace("leo", "lio")
            command = command.replace("neo", "lio").replace("rio", "lio").replace("jio", "lio").replace("track", "drag")

            if "lio" in command :
                if "open spotify" in command:
                    wb.open("https://open.spotify.com")

                elif "open youtube" in command:
                    wb.open("https://youtube.com")

                elif "open github" in command:
                    wb.open("https://github.com/dashboard")

                elif "open leetcode" in command:
                    wb.open("https://leetcode.com/u/Alisha_Khan6/")

                elif "open pinterest" in command:
                    wb.open("https://in.pinterest.com/homefeed/")

                elif "open linkedin" in command:
                    wb.open("https://www.linkedin.com/in/alisha-khan-6a44a1398/")

                elif "decrease volume" in command:
                    volume.SetMasterVolumeLevelScalar(0.5,None)

                elif "increase volume" in command:
                    volume.SetMasterVolumeLevelScalar(0.6,None)

                elif "mute" in command:
                    volume.SetMasterVolumeLevelScalar(0.0,None)

                elif "decrease brightness" in command:
                    current = sbc.get_brightness()[0]
                    sbc.set_brightness(
                        max(current - 20,0)
                    )

                elif "increase brightness" in command:
                    current = sbc.get_brightness()[0]
                    sbc.set_brightness(
                        min(current + 20,100)
                    )         

                elif "scroll down" in command:
                    voice_scroll = True 
                    scroll_direction = "down"

                elif "scroll up" in command:
                    voice_scroll = True 
                    scroll_direction = "up"

                elif "stop scroll" in command:
                    voice_scroll = False
                    scroll_direction = None 

                elif "cursor right" in command or "move right" in command:
                    voice_cursor = True
                    cursor_direction = "right"

                elif "cursor left" in command or "move left" in command:
                    voice_cursor = True
                    cursor_direction = "left"

                elif "stop" in command :
                    voice_cursor = False
                    cursor_direction = None

                elif "cursor up" in command or "move up" in command:
                    voice_cursor = True
                    cursor_direction = "up"

                elif "cursor down" in command or "move down" in command:
                    voice_cursor = True
                    cursor_direction = "down"

                elif "double click" in command:
                    pt.doubleClick()

                elif "right click" in command:
                    pt.rightClick()

                elif "click" in command:
                    pt.click()

                elif (
                    "drag" in command or
                    "hold mouse" in command or
                    "hold click" in command
                ):
                    pt.mouseDown()

                elif (
                    "release" in command or
                    "release mouse" in command
                ):
                    pt.mouseUp()

                elif "clear canvas" in command:
                    canvas[:] = 0

                elif "screenshot" in command :
                    filename = f"screenshot_{int(time.time())}.png"
                    pt.screenshot(filename)

                elif "play songs" in command:
                    music = True 
                    song = random.choice(songs)
                    p.mixer.music.load(
                        os.path.join("music",song)             #will give path
                    )
                    p.mixer.music.play()

                elif "pause" in command:
                    music = False
                

                waiting_for_command = False

        except Exception as e:
            print(e)

def listen():
    with sr.Microphone() as source:
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source, duration=0.5)

        audio = recognizer.listen(
        source,
        timeout=5,
        phrase_time_limit=4
        )

    try:
        command = recognizer.recognize_google(audio)
        command = command.lower()
        print(command)
        return command

    except :
        return ""

    
def draw_bar(frame, x, y, width, height, percent, title):
    # Background panel
    cv.rectangle(frame,
                 (x - 15, y - 40),
                 (x + width + 39, y + height + 15),
                 (40, 40, 40),
                 -1)

    # Title
    cv.putText(frame,
               title,
               (x, y - 10),
               cv.FONT_HERSHEY_DUPLEX,
               0.55,
               (235, 235, 235),
               1)

    blocks = 15
    gap = 4
    block_width = (width - (blocks - 1) * gap) // blocks

    filled_blocks = int((percent / 100) * blocks)

    for i in range(blocks):

        start_x = x + i * (block_width + gap)
        end_x = start_x + block_width

        # Filled blocks
        if i < filled_blocks:

            if percent < 40:
                color = (0, 255, 0)       # Green
            elif percent < 75:
                color = (0, 255, 255)     # Yellow
            else:
                color = (0, 0, 255)       # Red

        else:
            color = (70, 70, 70)          # Gray

        cv.rectangle(
            frame,
            (start_x, y),
            (end_x, y + height),
            color,
            -1
        )

    cv.putText(frame,
               f"{int(percent)}%",
               (x + width + 5, y + height - 5),
               cv.FONT_HERSHEY_DUPLEX,
               0.56,
               (255, 255, 255),
               1)
voice_thread = threading.Thread(target=voice_assistant)
voice_thread.daemon = True
voice_thread.start()
while True:
    isTrue , frame = capture.read()
    if not isTrue:
        break

    frame = cv.flip(frame,1)
    rgb = cv.cvtColor(frame,cv.COLOR_BGR2RGB)
    
    result = hands.process(rgb)   #as mediapipe works for rgb images as this ai model trained on rgb images
    key = cv.waitKey(1) & 0xFF

    if result.multi_hand_landmarks:
        for hand in result.multi_hand_landmarks:
            mp_draw.draw_landmarks(
                frame,
                hand,
                mp.solutions.hands.HAND_CONNECTIONS,
                landmark_drawing_spec = mp_draw.DrawingSpec(
                color=(160, 255, 100),
                thickness=1,
                circle_radius=3
                ),

                connection_drawing_spec = mp_draw.DrawingSpec(
                color=(255,255,255),    
                thickness=1
                )
                )
            
            index_tip = hand.landmark[8]
            thumb_tip = hand.landmark[4]
            
            # print(index_tip.x, index_tip.y, index_tip.z)
            height , width , channels = frame.shape

            # All Hands Points 
            index_up = hand.landmark[8].y < hand.landmark[6].y
            middle_up = hand.landmark[12].y < hand.landmark[10].y
            small_up = hand.landmark[20].y < hand.landmark[18].y
            thumb_up = hand.landmark[4].y < hand.landmark[2].y
            ring_up = hand.landmark[16].y < hand.landmark[14].y
            index_down = hand.landmark[8].y > hand.landmark[6].y
            middle_down = hand.landmark[12].y > hand.landmark[10].y
            ring_down = hand.landmark[16].y > hand.landmark[14].y 
            small_down = hand.landmark[20].y > hand.landmark[18].y
            thumb_down = hand.landmark[4].y > hand.landmark[2].y

            draw_gesture = (
            thumb_up and
            small_up and
            index_down and
            middle_down and
            ring_down
            )
          
            pixel_x = int(index_tip.x * width)
            pixel_y = int(index_tip.y * height)
            # cv.circle(frame,(pixel_x,pixel_y),10,(0,0,0),-1)

            pixel_t_x = int(thumb_tip.x * width)
            pixel_t_y = int(thumb_tip.y * height)
            # cv.circle(frame,(pixel_t_x,pixel_t_y),10,(255,0,0),-1)

            distance = ((pixel_t_x - pixel_x)**2 + (pixel_t_y - pixel_y)**2)**0.5
            okay = (distance < 35 and middle_up and ring_up and small_up) 
            
            bright_gesture = hand.landmark[4].y < hand.landmark[3].y and hand.landmark[3].y < hand.landmark[2].y and index_down and middle_down and ring_down and small_down
           
        # if draw_gesture and not draw_triggered:
        
        #     drawing_mode = not drawing_mode
        
        #     draw_triggered = True
        
        #     print("Drawing Mode:", drawing_mode)
        if draw_gesture:
            if draw_start_time is None:
                draw_start_time = time.time()
            elif time.time() - draw_start_time > 1 :
                if not draw_triggered:
                    drawing_mode = not drawing_mode
                    draw_triggered = True
                    print("Drawing Mode:",drawing_mode)
        else:
            draw_start_time = None
            draw_triggered = False
        
        if not draw_gesture:
            draw_triggered = False

        if okay and not volume_triggered:
            volume_mode = not volume_mode 
            if volume_mode:
                drawing_mode = False
               
            volume_triggered = True 
            print ("volume mode:",volume_mode)
        if not okay :
            volume_triggered = False 

        if not drawing_mode and not volume_mode:
            if bright_gesture:
                if bright_start_time is None:
                    bright_start_time = time.time()

                elif time.time() - bright_start_time > 2:   # Hold for 1 second
                    if not bright_triggered:
                        bright_mode = not bright_mode

                        if bright_mode:
                            drawing_mode = False
                            volume_mode = False

                        bright_triggered = True
                        print("Brightness Mode:", bright_mode)

            else:
                bright_start_time = None
                bright_triggered = False

        # Drawing Mode 
        if drawing_mode :
            c = "Draw"
            bright_mode = False
            h, w, _ = frame.shape
            index_tip = hand.landmark[8]                        # for index finger

            x = int(index_tip.x * w)                            # calculate from frame width and height then starts draw from that x,y point
            y = int(index_tip.y * h)  

            first_open = hand.landmark[8].y < hand.landmark[6].y
            first_down = hand.landmark[8].y > hand.landmark[6].y

            second_open = hand.landmark[12].y < hand.landmark[10].y
            second_down = hand.landmark[12].y > hand.landmark[10].y

            third_open = hand.landmark[16].y < hand.landmark[14].y
            third_down = hand.landmark[16].y > hand.landmark[14].y

            forth_open = hand.landmark[20].y < hand.landmark[18].y
            forth_down = hand.landmark[20].y > hand.landmark[18].y

            thumb_down = hand.landmark[4].y > hand.landmark[2].y

            fingers = [first_open,second_open,third_open,forth_open]
            count = fingers.count(True)
            draw = (0,0,255)

            thumb = hand.landmark[4].x > hand.landmark[3].x

            fist = first_down and second_down and third_down and forth_down and thumb

            # thumb = hand.landmark[4].x > hand.landmark[3].

            if fist:
               cv.circle(canvas, (x, y), 30, (0, 0, 0), -1)
               draw_prev_x, draw_prev_y = None , None
            elif thumb:
               draw_prev_x, draw_prev_y = None , None
            else:
                if first_open and second_down and third_down and forth_down and thumb_down:
                    draw = (0,0,255)
                elif first_open and second_open and third_down and forth_down and thumb_down:
                    draw = (0,255,0)
                if draw_prev_x is None:
                    draw_prev_x, draw_prev_y = x, y

                    # Draw line

                cv.line(canvas, (draw_prev_x, draw_prev_y), (x, y),draw, 5)       # draw line from last position to new position color thickness

                draw_prev_x, draw_prev_y = x, y
            # print(hand.landmark[8].y, hand.landmark[6].y)

        # Volume Mode       
        elif volume_mode:
            c = "Volume Mode"
            distance = ((pixel_t_x - pixel_x)**2 + (pixel_t_y - pixel_y)**2)**0.5
            min_distance = 30 
            max_distance = 200
            volume_level = (distance - min_distance)/(max_distance - min_distance)
            volume_level = max(0.0, min(volume_level, 1.0))
            volume.SetMasterVolumeLevelScalar(volume_level,None)
            # print(volume_level)
        
        # Brightness Mode
        elif bright_mode:
            c = "Brightness Mode"
            distance = ((pixel_t_x - pixel_x)**2 + (pixel_t_y - pixel_y)**2)**0.5
            min_distance = 30 
            max_distance = 200
            bright_level = (distance - min_distance)/(max_distance - min_distance)
            bright_level = max(0.0, min(bright_level, 1.0))
            brightness_percent = int(bright_level * 100)
            sbc.set_brightness(brightness_percent) 
        

        else:
            
            c = "Mouse Control"
            
            screen_width , screen_height = pt.size()
            mouse_x = int(((pixel_x - 0)/(width - 0))* screen_width)
            mouse_y = int(((pixel_y - 32)/(381 - 32))* screen_height)
            # pt.moveTo(mouse_x, mouse_y)  to see how it moves
            
            # if distance < 35:
            #     print("click")
            # else:
            #     print("far")
            # print(pixel_x,pixel_y)
             
            # EMA - for smooth cursor movement
            smooth_x = int(alpha*mouse_x + (1-alpha)*prev_x) 
            smooth_y = int(alpha*mouse_y + (1-alpha)*prev_y) 

            # Click

            pt.moveTo(smooth_x,smooth_y)
            if distance < 35 and clicked == False:
                pt.click()
                clicked = True

            if distance > 35:
                clicked = False
            prev_x = smooth_x
            prev_y = smooth_y

            # For Scroll 

            current_scroll_y = int(hand.landmark[8].y * height)

            # if index_up & middle_up:
            #     pt.scroll(50) 
            # diff = current_scroll_y - prev_scroll_y
            # if index_up & middle_up:
            #     if diff <-20:
            #         pt.scroll(100)
            #     elif diff > 20 :
            #         pt.scroll(-100)
            
            ring_down = hand.landmark[16].y > hand.landmark[14].y 
            small_down = hand.landmark[20].y > hand.landmark[18].y
            middle_down = hand.landmark[12].y > hand.landmark[10].y

            if index_up and middle_up and ring_down and small_down:
                if current_scroll_y < 150 :
                    pt.scroll(50)
                elif current_scroll_y > 250 :    
                    pt.scroll(-50)      

            prev_scroll_y = current_scroll_y


            # Screenshot 

            fist = thumb_up and index_up and middle_up and ring_up  and small_up 

            if fist:
                if screenshot_start is None:
                    screenshot_start = time.time()
                elif time.time() - screenshot_start > 2 and not screenshot_taken:
                    print("screenshot")
                    filename = f"screenshot_{int(time.time())}.png"
                    pt.screenshot(filename)
                    show_time = True
                    message = time.time()
                    screenshot_taken = True
            else:
                screenshot_start = None
                screenshot_taken = False

            # Screenshot Part complete 

            # Music Control

            rock = index_up and small_up  and middle_down and ring_down      

            if rock and not music_triggered:
                if not song_loaded:
                    song = random.choice(songs)
                    p.mixer.music.load(
                        os.path.join("music",song)             #will give path
                    )
                    p.mixer.music.play()
                    show_start = True
                    message_1 = time.time()
                    status_text = "PLAYING MUSIC"
                    # k.send("play/pause media")
                    print("play music")
                    music_triggered = True
                    song_loaded = True
                    music_playing = True

                else:
                    if music_playing:
                        p.mixer.music.pause()
                        show_start = True
                        message_1 = time.time()
                        status_text = "MUSIC PAUSED"
                        print("Paused")

                        music_playing = False
                    else:
                        p.mixer.music.unpause()
                        music_playing = True
                music_triggered = True

            if not rock:
                music_triggered = False

            # music control part finished
            pinky_thumb = small_up and thumb_up and index_down and middle_down and ring_down
        
        
            
    if volume_mode:
        display_volume = 0.2 * volume_level + 0.8 * display_volume 
        volume_percent = display_volume * 100
        draw_bar(
        frame,
        width - 240,
        height - 60,
        180,
        20,
        volume_percent,
        "Volume"
        )
    
    if bright_mode:
        draw_bar(
        frame,
        width - 240,
        height - 60,
        180,
        20,
        brightness_percent,
        "Brightness"
        )

    if show_time:
        cv.putText(
        frame,
        "SCREENSHOT SAVED",
        (width - 300, 50),
        cv.FONT_HERSHEY_DUPLEX,
        0.7,
        (255,255,0),
        2,
        lineType=cv.LINE_AA  
        )
        if time.time() - message > 2 :
            show_time = False      

    if show_start:
        cv.putText(
        frame,
        status_text,
        (width - 300, 50),
        cv.FONT_HERSHEY_DUPLEX,
        0.6,
        (255,255,0),
        2,
        lineType=cv.LINE_AA  
        )
        if time.time() - message_1 > 2 :
            show_start = False

    if volume_mode:
        cv.putText(
        frame,
        f"MODE: {c}",
        (20,50),
        cv.FONT_HERSHEY_DUPLEX,
        0.7,
        (255, 255, 0),
        2,
        lineType=cv.LINE_AA  
        )
        
    cv.putText(
    frame,
    f"MODE: {c}",
    (20,50),
    cv.FONT_HERSHEY_DUPLEX,
    0.7,
    (160, 255, 100),
    2,
    lineType=cv.LINE_AA  
    )
    frame = cv.add(frame, canvas)

    cv.imshow('video',frame)
        
    if voice_scroll:

        if scroll_direction == "down":
            pt.scroll(-30)
        elif scroll_direction == "up":
            pt.scroll(30)
    
    if voice_cursor:
        x, y = pt.position()

        if cursor_direction == "left":
            pt.moveTo(x - cursor_speed, y)

        elif cursor_direction == "right":
            pt.moveTo(x + cursor_speed, y)

        elif cursor_direction == "up":
            pt.moveTo(x, y - cursor_speed)

        elif cursor_direction == "down":
            pt.moveTo(x, y + cursor_speed)
            
    if key == ord('q'):
        break 

capture.release()
cv.destroyAllWindows()