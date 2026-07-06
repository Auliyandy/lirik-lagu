import sys
import time

def lirikLagu():
    lirik = [
        ("Bye - Ariana Grande", 0.1), 
        ("▶︎ •၊၊||၊|။||||။‌‌‌‌‌၊|• 01:02", 0.0),
        ("\nIt's over, it's over, oh, yeah", 0.1),
        ("This ain't the first time I've been hostage to these tears", 0.06),
        ("I can't believe I'm finally movin' through my fears", 0.1),
        ("At least I know how hard we tried, both you and me", 0.07),
        ("Didn't we? Didn't we?", 0.17),
        ("\nSo I grab my stuff", 0.1),
        ("Courtney just pulled up in the driveway", 0.1),
        ("\nIt's time", 0.4),
        ("Bye-bye", 0.28),
        ("Boy bye", 0.3),
        ("Bye-bye", 0.2),
        ("\nIt's over, it's over, oh, yeah", 0.1),
        ("Bye-bye", 0.3),
        ("Boy, it's mine", 0.19),
        ("Bye-bye", 0.2),
        ("\nIt's over, it's over, oh, yeah", 0.1),
        ("\n \nBy: ⋆˚࿔𝐴𝑙𝑖𝑝𝑎ℎ˚⋆", 0.05)
    ]
    
    # delay = [1.5, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1]
    print()
    time.sleep(1)
    for i,(baris_lagu, delay_karakter) in enumerate(lirik):
        for karakter in baris_lagu:
            print(karakter, end='')
            sys.stdout.flush()
            time.sleep(delay_karakter)
        print( '' )
    print()
    
lirikLagu()
