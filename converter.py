#Definējam konstantas, kas tiks izmantotas konvertācijai starp dažādām mērvienībām
KM_TO_MI = 0.621371
KG_TO_LB=2.20462
L_TO_GAL=0.264172
DOLLAR_TO_EURO=0.84235020
#Jautājumi un atbildes, lai noskaidrotu konversiju
print("Izvēlies konversiju: 1)km<->mi 2)kg<->lb 3)l<->gal 4)dollar<->euro")
#jāpārveido uz int, lai varētu izmantot kā izvēli
choice = int(input("Ievadi izvēli (1-4): "))
print(choice)
#Konversija starp kilometriem un jūdzēm
if choice == 1:
        print("Virziens: 1)km->mi 2)mi->km")
        direction = int(input("Ievadi virzienu (1-2): "))
        if direction==1:
            km = float(input("Ievadi kilometrus: "))
            mi = km * KM_TO_MI
            print(f"{round(km, 2)} km ir {round(mi, 2)} mi.")
        elif direction==2:
            mi = float(input("Ievadi jūdzes: "))
            km = mi / KM_TO_MI
            print(f"{round(mi, 2)} mi ir {round(km, 2)} km.") 
#Konversija starp kilogramiem un mārciņām
elif choice == 2:
        print("Virziens: 1)kg->lb 2)lb->kg")
        direction = int(input("Ievadi virzienu (1-2): "))
        if direction==1:
            kg = float(input("Ievadi kilogramus: "))
            lb = kg * KG_TO_LB
            print(f"{round(kg, 2)} kg ir {round(lb, 2)} lb.")     
        elif direction==2:                
            lb = float(input("Ievadi mārciņas: "))
            kg = lb / KG_TO_LB
            print(f"{round(lb, 2)} lb ir {round(kg, 2)} kg.")
#Konversija starp litriem  un galoniem
elif choice == 3:
        print("Virziens: 1)l->gal 2)gal->l")
        direction = int(input("Ievadi virzienu (1-2): "))
        if direction==1:        
            l = float(input("Ievadi litrus: "))
            gal = l * L_TO_GAL
            print(f"{round(l, 2)} l ir {round(gal, 2)} gal.")
        elif direction==2:
            gal = float(input("Ievadi galonus: "))
            l = gal / L_TO_GAL
            print(f"{round(gal, 2)} gal ir {round(l, 2)} l.")
#Konversija starp dolāriem un eiro
elif choice == 4:
        print("Virziens: 1)dollar->euro 2)euro->dollar")
        direction = int(input("Ievadi virzienu (1-2): "))
        if direction==1:        
            dollar = float(input("Ievadi dolārus: "))
            euro = dollar * DOLLAR_TO_EURO
            print(f"{round(dollar, 2)} dollar ir {round(euro, 2)} euro.")
        elif direction==2:
            euro = float(input("Ievadi eiro: "))
            dollar = euro / DOLLAR_TO_EURO
            print(f"{round(euro, 2)} euro ir {round(dollar, 2)} dollar.")