def óraperc(percek):
    óra = percek // 60
    perc = percek % 60
    return str(óra) + ' óra ' + str(perc) + ' perc'

for i in range(3):
    cim=input("Add meg egy film címét: ")
    ido=int(input("Hány perces a film: "))
    idotartam = óraperc(ido)
    print(f"A(Z){cim}: című film {idotartam} hosszú.")
