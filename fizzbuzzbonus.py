#pieņem argumentus no komandrindas
#1.arguments ir skaitlis, līdz kuram izprintēt numurus
#2.arguments ir "jazz", ja vēlas izprintēt arī numurus, kas dalās ar 3.argumentu
#3.arguments ir daītājs, kas jāpārbauda
import sys
#pārbauda argumentu skaitu un vai tas ir cipars
if len(sys.argv) < 2 or not sys.argv[1].isdigit() or not sys.argv[3].isdigit():
    print("Lūdzu, ievadiet derīgu argumentu.")
    sys.exit(1)

print(sys.argv)
#izprintē numurus no 1 līdz ievadītajam argumentam
for i in range(1, int(sys.argv[1]) + 1):
    if i % int(sys.argv[3]) == 0:
        print(sys.argv[2])
    else:
        print(i)
