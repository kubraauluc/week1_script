import random

##### ÖDEVVVV
# maç sonucunun yüzdeliklerini hesaplayacağız.
# beraberelik yüzde 50
# iğdirin ya da tractorün gazanma ihtimeli de ayrı ayrı yüzde 25

def percentage(percent, whole):
  return (percent * whole) / 100.0

def igdirfk_traktorfc():
    ## one million times
    igdir_count = 0
    traktor_count = 0
    bereberlix = 0
    a = 0
    while a < 10000:
        zar1 = random.randint(1, 6)
        zar2 = random.randint(1, 6)

        print(f" İlk zar: {zar1}")
        print(f" İkinci zar: {zar2}")

        if zar1%2 == 0 and zar2%2 == 0:
            print("İkisi de çift geldi, o yüzden")
            print("Dıddırırıddı Traktör")
            kazanan = 1
        elif zar1%2 == 1 and zar2%2 == 1:
            print("İkisi de tek geldi, o yüzden")
            print("İğdir")
            kazanan = 2
        else:
            print("Biri tek biri çift geldi, o yüzden")
            print("berabere")
            kazanan = 3

        if kazanan == 1: #t
            traktor_count = traktor_count + 1
        elif kazanan == 0:
            bereberlix = bereberlix + 1
        elif kazanan == 3:
            igdir_count = igdir_count + 1
        a += 1

        print(f"Iğdır için yüzde {int(percentage(igdir_count, 10000))}")
        print(f"Traktör için yüzde {int(percentage(traktor_count, 10000))}")
        print(f"Beraberlik için yüzde {int(percentage(bereberlix, 10000))}")

igdirfk_traktorfc()
