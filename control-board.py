import time 
import subprocess

def speak(words):
    subprocess.run(["espeak", words])

print ("SYSTEM BOOTING...")
speak ("sentinel online")
time.sleep (2) 

print ("PLEASE LOG IN...")
speak ("please log in")
time.sleep (2)

speak ("please type in name")

name = input ("PLEASE TYPE NAME...")

print ("HELLO", name)
speak (f"hello {name}")

while True:
    speak ("input command")
    command = input ("INPUT COMMAND...").upper().strip()
    
    if command == "SCAN":
        print ("SCANNING AREA...")
        speak ("scanning area")
        time.sleep (3)
        print ("AREA CLEAR.")
        speak("Area clear")
    
    elif command == "RUN PROTOCOL 1":
        print ("RUNNING NOW...")
        speak ("running now")
        # Ubuntu-only: open in gnome-terminal using user's npm-global openclaw
        cmd = "/home/sentinal/.npm-global/bin/openclaw dashboard"
        try:
            subprocess.Popen(["gnome-terminal", "--", "bash", "-lc", f'{cmd}; exec bash'], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True)
            print ("openclaw dashboard started in gnome-terminal.")
            speak ("openclaw dashboard started")
        except FileNotFoundError:
            print ("gnome-terminal or openclaw not found on PATH")
            speak ("gnome terminal or openclaw not found")
        # Run LM_Studio.AppImage from ~/Downloads and wait for it to finish
        app_path = "/home/sentinal/Downloads/LM_Studio.AppImage"
        try:
            print ("Starting LM_Studio.AppImage --no-sandbox (launched in background)...")
            speak ("starting el em studio")
            proc = subprocess.Popen([app_path, "--no-sandbox"], stdout=subprocess.DEVNULL, stderr=subprocess.STDOUT, start_new_session=True)
            print (f"LM_Studio started (pid {proc.pid}).")
            speak ("el em studio started")
        except FileNotFoundError:
            print ("LM_Studio.AppImage not found or not executable")
            speak ("el em studio not found")
        except PermissionError:
            print ("LM_Studio.AppImage not executable — try chmod +x")
            speak ("app image not executable")
        time.sleep (2)
        print ("SYSTEM ONLINE.")
        speak ("system online")
    
    elif command == "STATUS":
        print ("SENTINEL: ONLINE")
        speak ("sentinel online")
        time.sleep (2)
        print ("BATTERY: ?% ")
        speak ("battery 100%")
        time.sleep (1)
        print ("LIDAR: OFFLINE")
        speak ("lidar offline")
        time.sleep (2)
        print ("VISION: OFFLINE")
        speak ("vision offline")
        time.sleep (2)
        print ("INTERNET: OFFLINE")
        speak ("internet offline")

    elif command == "RUN PROTOCOL 2":
        confirm = input ("ARE YOU SURE ?: Y/N?  ").upper().strip()
        speak ("are you sure")
        if confirm == "Y":
            print ("STARTING LAUNCH SEQUENCE IN 3, 2, 1...")
            speak("starting launch sequence in 3, 2, 1.")
        elif confirm == "N":
            print ("LAUNCH SEQUENCE CANCELLED.")
            speak ("launch sequence cancelled")
        else:
            print ("CANCELLED: Unrecognized response.")
            speak ("cancelled unrecognized response")

    elif command == "SHUTDOWN":
        print("SENTINEL OFFLINE.")
        speak ("sentinel offline")
        break
    
    else:
        print ("VIRUS DETECTED")
        speak ("virus, virus, virus, virus, virus")
        time.sleep(2)
        print ("WARNING: Threat contained. Resuming operations.")
        speak ("warning threat contained resuming operations")
        continue

