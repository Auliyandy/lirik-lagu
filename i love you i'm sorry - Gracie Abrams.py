import sys #import sys buat library yang berkaitan sama sistem
import time #import time buat library delay (jeda lirik lagunya)

def lirik_lagu():
    lirik = [ #list ya ges namanya makanya pake []
        ("I Love You, I'm Sorry - Gracie Abrams", 0.09),
        ("\nI love you, I'm sorry", 0.09), #0.x dibelakang itu buat delay antar tulisan aka berapa lama ngetiknya gitu, pokoknya buat penanda berapa lama tulisannya bakal muncul gitu dah
        ("You were the best but you were the worst" , 0.05), #0.x dibelakang itu buat delay antar tulisan aka berapa lama ngetiknya gitu, pokoknya buat penanda berapa lama tulisannya bakal muncul gitu dah
        ("As sick as it sounds, I loved you first" , 0.05), #0.x dibelakang itu buat delay antar tulisan aka berapa lama ngetiknya gitu, pokoknya buat penanda berapa lama tulisannya bakal muncul gitu dah
        ("I was a dick, it is what it is" , 0.05), #0.x dibelakang itu buat delay antar tulisan aka berapa lama ngetiknya gitu, pokoknya buat penanda berapa lama tulisannya bakal muncul gitu dah
        ("A habit to kick, (the age-old curse)" , 0.05), #0.x dibelakang itu buat delay antar tulisan aka berapa lama ngetiknya gitu, pokoknya buat penanda berapa lama tulisannya bakal muncul gitu dah
        ("I tend to laugh whenever I'm sad" , 0.05), #0.x dibelakang itu buat delay antar tulisan aka berapa lama ngetiknya gitu, pokoknya buat penanda berapa lama tulisannya bakal muncul gitu dah
        ("I stare at the crash, (it actually works)" , 0.05), #0.x dibelakang itu buat delay antar tulisan aka berapa lama ngetiknya gitu pokoknya buat penanda berapa lama tulisannya bakal muncul gitu dah
        ("Making amends, this shit never ends" , 0.05), #0.x dibelakang itu buat delay antar tulisan aka berapa lama ngetiknya gitu pokoknya buat penanda berapa lama tulisannya bakal muncul gitu dah
        ("I'm wrong again, wrong again" , 0.07), #0.x dibelakang itu buat delay antar tulisan aka berapa lama ngetiknya gitu, pokoknya buat penanda berapa lama tulisannya bakal muncul gitu dah
        ("\nCoded by alyandrl_" , 0.05), #0.x dibelakang   itu buat delay antar tulisan aka berapa lama ngetiknya gitu, pokoknya buat penanda berapa lama tulisannya bakal muncul gitu dah
    ]
    
    delay = [0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.15, 0.15, 0.15, 0.1, 0,1] #ini juga list ygy, tapi ini list buat delay antar baris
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