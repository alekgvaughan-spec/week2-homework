#Informācijas ievade
print("Ievadi vecumu:")
age = input()
if age.isdigit() and int(age) > 0:
    age = int(age)
else:   print("Lūdzu, ievadi derīgu vecumu skaitliskā formā.")   
print("Vai ir autovaditāja apliecība? (j/n)")
license = bool(input()=="j")
print("Vai ir studenta apliecība? (j/n)")
student = bool(input() == "j")
print("Vai ir veterāns? (j/n)")
veteran = bool(input()=="j")

#Izvade par balsošanas tiesībām
if age >= 18:
    print("Balsošana: Jā")
    Balsosana = True
else:   print("Balsošana: Nē")

#Par auto īri
if age >= 21 and license:
    print("Auto īre: Jā")
    Auto_ire = True
else:   
    print("Autoīre: Nē")
    Auto_ire = False

#Par senioru atlaidi
if age >= 65 and veteran:
    print("Senioru atlaide: Jā")
    senioru_atlaide = True
else:  
    print("Senioru atlaide: Nē")
    senioru_atlaide = False 

#Par studentu atlaidi
if age >=16 and age<26 and bool(student == "j") :
    print("Studentu atlaide: Jā")
    studentu_atlaide = True
else:  
    print("Studentu atlaide: Nē")
    studentu_atlaide = False 
#f-string izvade
print(f"{'Var balsot,'if Balsosana else 'Nevar balsot,'}", f"{'var īrēt auto,' if Auto_ire else 'nevar īrēt auto,'}", f"{'var saņemt senioru atlaides' if senioru_atlaide else 'nevar saņemt senioru atlaides'}", f"{'un var saņemt studentu atlaides' if studentu_atlaide else 'un nevar saņemt studentu atlaides'}")