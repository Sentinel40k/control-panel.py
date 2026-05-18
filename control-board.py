import time 
import subprocess

def speak(words):
    subprocess.run(["espeak", words])

print ("SYESTEM BOOTING...")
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
        time.sleep (4)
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
        print ("VISON: OFFLINE")
        speak ("vison offline")
        time.sleep (2)
        print ("INTERNET: OFFLINE")
        speak ("internet offline")

    elif command == "RUN PROTOCOL 2":
        command = input ("ARE YOU SURE ?: Y/N?  ")
        speak ("are you sure")
        if command == "Y":
            print ("STARTING LAUNCH SEQUNCE IN 3, 2, 1...")
            speak("starting launch sequnce in 3, 2, 1.")
        elif command == "N":
            print ("LAUCH SEQUNCE CANCELLED.")
            speak ("luanch sequnce cancelled ")
      

    elif command == "SHUTDOWN":
        print("SENTINEL OFFLINE.")
        speak ("sentinel offline")
        break
    
    else:
        print ("VIRUS DETECTED")
        speak ("virus, virus, virus, virus, virus")
        break

