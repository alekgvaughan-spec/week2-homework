#Izvade 2 tipiem
skaitlis=int(30)
teksts=str("Sveiki")
print(type(skaitlis))
print(type(teksts))

#Virkņu savienošana
#Teksta elementu savienošana(savieno kopā simbolus)
print("3"+"4")
#Skaitļu elementu savienošana(saskaita skaitļus)
print(3+4)

#Truthy/Falsy vērtības
#Visas Truth vērtības- jebkura aizpildīta virkne ir True(arī tukšuma simbols, vai simbolu virkne)
print(bool("Sveiki"))
print(bool([1,2,3])) 
print(bool("0"))
#Visas false vērtības- tukša virkne, tukšs saraksts, skaitlis 0, None
print(bool(""))
print(bool([]))
print(bool(0))
print(bool(None))

#Robežgadījumi
#print(int("abc")) #Izmet kļūdu, jo "abc" nav skaitlis. ABC ir simboli. Nedefinējot vērtību, vai definējot str izvadīs pareizi šos simbolus
print(int("123")+100) #Izvadīs 123, jo "123" ir skaitlis, kas var tikt konvertēts uz int. 100 arī skaitlis. Pirms izvades abi int skaitļi tiek saskaitīti
print(int("3")) #Izvadīs 3, jo "3" ir skaitlis, kas var tikt konvertēts uz int. Izvadīs 3
#print(int("3.14")) Izmet kļūdu, jo "3.14" nav skaitlis, kas var tikt konvertēts uz int. "3.14" ir simboli, kas nevar tikt konvertēti uz int, jo int nevar saturēt decimāldaļas
print(float("3.1418")) #izvadīs skaitli, kas tiek konvertēts uz float, jo "3.1418" ir simboli, kas var tikt konvertēts uz float. Izvadīs 3.1418

#Skaitļu pārveidošana
print(int(3.14)) #Izvadīs 3, jo int konvertē skaitli uz veselām daļām, noņemot decimāldaļas
print(float(3)) #Izvadīs 3.0, jo float konvertē skaitli uz decimāldaļām, pievienojot .0
print(int(float("3.14"))) #Izvadīs 3, jo float("3.14") konvertē "3.14" uz 3.14, un int(3.14) konvertē 3.14 uz 3, noņemot decimāldaļas
print(float(1e3)) #Izvadīs 1000.0, jo 1e3 ir zinātniskā pieraksta forma, kas nozīmē 1 reizināts ar 10 pakāpē 3, kas ir vienāds ar 1000.0
print(int(1e3)) #Izvadīs 1000, jo 1e3 ir zinātniskā pieraksta forma, kas nozīmē 1 reizināts ar 10 pakāpē 3, kas ir vienāds ar 1000. int konvertē šo skaitli uz veselām daļām, izvadot 1000

#Citi gadījumi
print(0.1+0.2==0.3) #Izvadīs False, jo 0.1 un 0.2 ir decimāldaļas, kas nevar tikt precīzi attēlotas binārā formā, un to summa ir nedaudz lielāka par 0.3, tāpēc rezultāts ir False
print(0.1+0.2) #Izvadīs 0.300000
print(round(2.5)) #Izvadīs 2, jo round funkcija noapaļo skaitli uz tuvāko veselo skaitli, kas ir pāra skaitlis
print(round(3.5)) #Izvadīs 4, jo round funkcija noapaļo skaitli uz tuvāko veselo skaitli, kas ir pāra skaitlis
print(round(1.5)) #Izvadīs 2, jo round funkcija noapaļo skaitli uz tuvāko veselo skaitli, kas ir pāra skaitlis
