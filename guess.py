print("Ievadi skaitli no 1 līdz 100")
a=input()
AMs=10
from ast import While
import random
skaitlis= random.randint(1,100)


while True:
    #Pārbauda vai ievadītais ir korekts
    if not a.isdigit():
        print("Ievadītais nav skaitlis")
    else:
        a=int(a)
        if a<1 or a>100:
            print("Ievadītais skaitlis nav no 1 līdz 100")
        else:
            if a==skaitlis:
                print(f"Apsveicu, jūs uzminējāt skaitli {skaitlis} ar {10-AMs} mēģinājumiem!")
                print("Vai vēlaties spēlēt vēlreiz? (jā/nē)")
                atbilde=input()
                if atbilde=="jā":
                    AMs=10
                    skaitlis= random.randint(1,100)
                    print("Ievadiet jaunu skaitli no 1 līdz 100")
                    a=input()
                else:
                    break
        if int(a)<skaitlis:
                AMs-=1
                print(f"Par mazu! Jums palikuši {AMs} mēģinājumi.")
        else:
                AMs-=1
                print(f"Par lielu! Jums palikuši {AMs} mēģinājumi.")
    if AMs==0:
        print(f"Jūs izmantojāt visus mēģinājumus. Atbilde:{skaitlis}")
        print("Vai vēlaties spēlēt vēlreiz? (jā/nē)")
        atbilde=input()
        if atbilde=="jā":
            AMs=10
            skaitlis= random.randint(1,100)
        else:
            break
        print("Ievadiet jaunu skaitli no 1 līdz 100")
    a=input()


