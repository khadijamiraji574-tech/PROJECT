# Mfumo wa Umeme: Kutoka matumizi hadi malipo

print("====== MFUMO WA MALIPO YA UMEME ======\n")

# Taarifa za mteja
jina = input("Ingiza jina la mteja: ")
meter = input("Ingiza namba ya mita: ")

# Unit zilizotumika
unit = float(input("Ingiza unit zilizotumika: "))

# Bei ya unit moja
bei_kwa_unit = 350

# Kukokotoa bili
gharama = unit * bei_kwa_unit

# Kodi ya huduma
huduma = 5000

# Jumla yote
jumla = gharama + huduma

print("\n======= RISITI YA UMEME =======")
print("Jina la mteja :", jina)
print("Namba ya mita :", meter)
print("Unit zilizotumika :", unit)
print("Bei kwa unit :", bei_kwa_unit, "TZS")
print("Gharama ya unit :", gharama, "TZS")
print("Huduma charge :", huduma, "TZS")
print("Jumla ya kulipa :", jumla, "TZS")

# Malipo
malipo = float(input("\nWeka kiasi kilicholipwa: "))

# Kukagua malipo
if malipo >= jumla:
    baki = malipo - jumla
    print("\nMalipo yamefanikiwa.")
    print("Salio lako ni:", baki, "TZS")
else:
    deni = jumla - malipo
    print("\nMalipo hayajakamilika.")
    print("Bado unadaiwa:", deni, "TZS")

print("\nAsante kwa kutumia huduma ya umeme.")