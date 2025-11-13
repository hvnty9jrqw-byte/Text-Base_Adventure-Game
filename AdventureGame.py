import os
os.system("clear")
import time

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')
#Clears the screen after every advance

def pause(seconds):
    time.sleep(seconds)
#A small helper for slowing the text speed

def intro(): #The intro that explains the story of the game
    clear_screen()
    print("""
                      @>-----<>-------<>-------<>-----<@
                       🔥SAVE OR ESCAPE THE SPACESHIP🚀
                      @>-----<>-------<>-------<>-----<@
    """)
    pause(2.5)
    
    print(f"""
    🌌You were sent on a mission to excavate a nearby asteroid rumored to be rich
    in resources vital to an important project. But theres a major problem—
    the navigation system has malfunctioned, and as the ships technician,
    its up to you to fix it🪐.

    While working on the navigation console, a thunderous 💥explosion💥 shakes the ship.
    The emergency lights flicker on, bathing everything in red as sirens scream
    through the corridors. You sprint down the hallway, searching for either
    an escape route or a safe place to wait for rescue 🛰️.
    """)
    
    print("""
    \nAs you run, you spot a sign:
    ➤ Launchpod Deck → Right
    ➤ Safe Hab-3 ← Left
    """)#The other part of the intro
    choice = input("Do you go 'Left' or 'Right'? ").lower()
    
    if choice == 'left':
        Safe_Hab()
    elif choice == 'right':
        Launchpod_Deck()
    else:
        print("Invalid choice. Try again.")
        intro()

def Safe_Hab():
    clear_screen()
    print("""
          ------------------------------------------------------------
    You turn left toward Safe Hab-3, hoping to reach the ships control systems,
    but the corridor is partially collapsed. Theres a stairwell leading down,
    and an elevator that also seems operational.
    """)
    choice = input("Do you take the 'Stairs' or the 'Elevator'? ").lower()
    
    if choice == 'stairs':
        print("You dash down the stairs.")
        pause(1.5)
        print("But the spreading fire engulfs the passage!")
        pause(1.5)
        print("❌ GAME OVER 🔥")#The game over, resets you to 'Play Again'
        pause(3.5)
        Play_Again()
    elif choice == 'elevator':
        Control_Panel()
    else:
        print("Invalid choice. Try again.")
        Safe_Hab()
        
def Control_Panel():
    clear_screen()
    print("""
          -------------------------------------------------------
    The elevator ride is surprisingly smooth. When the doors slides open,
    you step into the control room. Sparks crackle from a console,
    and a red wire dangles loose. Could that be the cause of the malfunction?
    """)
    choice = input("Do you 'Cut' the wire or 'Leave' it alone? ").lower()
    
    if choice == 'cut':
        print("You snip the wire—suddenly") 
        pause(1.5)
        print("The lights return to normal and the sirens stop.")
        print("You wonder why all of that was caused by a simple wire")
        print("But you just let it be and continue on course to complete the mission.")
        pause(4.5)
        print("✅ YOU SAVED THE SHIP 🎉")#The game win, resets you to 'Play Again'
        pause(3.5)
        Play_Again()
    elif choice == 'leave':
        print("You hesitate, doing nothing.")
        pause(1.5)
        print("Moments later, the systems overload and the ship explodes!")
        pause(2)
        print("❌ GAME OVER 💥")#The game over, resets you to 'Play Again'
        pause(3.5)
        Play_Again()
    else:
        print("Invalid choice. Try again.")
        Control_Panel()
        
def Launchpod_Deck():
    clear_screen()
    print("""
          ---------------------------------------------------------------------
    You sprint right toward the Launchpod Deck, hoping to escape before the ship blows.
    When you arrive, you see only two pods remaining. Both look intact—mostly.
    """)
    choice = input("Do you enter the 'First' or 'Second' pod? ").lower()
    
    if choice == 'first':
        print("You climb into the first pod and notice two buttons—one blue, one red.")
        pause(2.5)
        Launch_Pod()
    elif choice == 'second':
        print("You board the second pod and launch.")
        pause(1.5)
        print("But its damaged. You're ejected into the void!")
        pause(1.5)
        print("❌ GAME OVER 🥶")#The game over, resets you to 'Play Again'
        pause(3.5)
        Play_Again()
    else:
        print("Invalid choice. Try again.")
        Launchpod_Deck()
        
def Launch_Pod():
    clear_screen()
    choice = input("Do you press the 'Blue' or 'Red' button? ").lower()
    
    if choice == 'blue':
        print("The engines ignite smoothly.")
        pause(1.5)
        print("And you escape just before the ship detonates.")
        print("You treavel through the vastenss of space in your pod")
        print("Eventually you reach a space station where you are sent back home")
        pause(2)
        print("✅ YOU SURVIVED 🚀")#The game win, resets you to 'Plat Again'
        pause(3.5)
        Play_Again()
    elif choice == 'red':
        print("You press the red button.")
        pause(1.5)
        print("An alarm blares, and the pod self-destructs!")
        pause(1.5)
        print("❌ GAME OVER 💥")#The game over, resets you to 'Play Again'
        pause(3.5)
        Play_Again()
    else:
        print("Invalid choice. Try again.")
        Launch_Pod()

def Play_Again():#The play again area for when you have either completed it or lost
    clear_screen()
    print("Congratulations, you have completed the adventure game! 🎉")
    playagain = input("Would you like to play again? 'Yes' or 'No': ").lower()
    
    if playagain == 'yes':
        intro()
    else:
        print("\nThanks for playing. See you next mission!")
intro()