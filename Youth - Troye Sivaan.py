import sys
import time

def lirik_lagu():
    lirik = [
        ("Youth-Troye Sivan", 0.1),
        ("\nAnd when the lights start flashing like a photo booth", 0.09),
        ("And the stars exploding, we'll be fireproof", 0.1),
        ("\nMy youth, my youth is yours", 0.1),
        ("Trippin' on skies, sippin' waterfalls", 0.08),
        ("My youth, my youth is yours", 0.1),
        ("Runaway now and forevermore", 0.08),
        ("My youth, my youth is yours", 0.1),
        ("A truth so loud you can't ignore", 0.07),
        ("My youth", 0.1),
        ("My youth", 0.1),
        ("My youth", 0.13),
        ("My youth is yours", 0.1),
        ("\nCreated by alyandrl_", 0.15),
    ]
    
    delay = [0.2, 0.11, 0.28, 0.5, 0.09, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.17, 0.3, 0.1]
    print()
    time.sleep(1) #codingan ditamap kode dibawah tuh bakal jalan kalo udah ke delay selama sekian detik
    for i, (baris_lagu, delay_karakter) in enumerate (lirik): #looping
        for karakter in baris_lagu: #looping juga ygy. jadi for tuh buat looping keiii
            print(karakter, end='') #fungsi end diakhir itu biar karakternya tuh tetep bisa sejajar. jadi klo gada end '' tuh tiap karakter huruf malah turun atau jadi kaya ke enter gitu
            sys.stdout.flush()
            time.sleep(delay_karakter)
        time.sleep(delay[i])
        print( '' )
    print()
    
lirik_lagu()