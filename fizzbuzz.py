#pieņem argumentu no komandrindas
import sys
#pārbauda argumentu skaitu un vai tas ir cipars
if len(sys.argv) < 2 or not sys.argv[1].isdigit():
    print("Lūdzu, ievadiet derīgu argumentu.")
    sys.exit(1)


#izprintē numurus no 1 līdz ievadītajam argumentam
for i in range(1, int(sys.argv[1]) + 1):
    if i % 3 == 0 and i % 5 == 0:
        print("FizzBuzz")
    elif i % 3 == 0:
        print("Fizz")
    elif i % 5 == 0:
        print("Buzz")
    else:
        print(i)
