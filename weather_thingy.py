# Bu script (and / or / not) operatorlerini ogrenmek icin yapilmis bir projedir, ciddiye alinmamalidir.

temp = float(input("Kac Derece? >  "))
unit = input("Hangi derece metriginde? (C/F/K) >  ")
gunesli_input = (input("Hava Guneslimi? (Evet/Hayir) >  "))
gunesli = gunesli_input == "Evet"

# Dereceyi metriklere bolup, butun metriklerdeki dereceleri gormenizi saglayacak bir if fonksiyonu.

if unit == "C":
    tempF = (temp * 9/5) + 32
    tempK = temp + 273.15
    tempC = temp
elif unit == "F":
    tempC = (temp - 32) * 5/9
    tempK = (temp - 32) * 5/9 + 273.15
    tempF = temp
elif unit == "K":
    tempC = temp - 273.15
    tempF = (temp - 273.15) * 9/5 + 32
    tempK = temp
else:
   print("Girdiginiz Metrik Yanlis, Lutfen Celsius, Fahrenheit yada Kelvin Metrigi Girin. (C/F/K)")
   
if 0 > tempC and gunesli:
    print("Hava Soguk ve Gunesli!🌥️")
elif 0 > tempC and not gunesli:
    print("Hava Soguk ve Karanlik!🥶")
elif 25 > tempC and gunesli:
    print("Hava Ilik ve Gunesli!🌤️")    
elif 25 > tempC and not gunesli:
    print("Hava Ilik ve Karanlik!🌨️")
elif 40 > tempC and gunesli:
    print("Hava Sicak ve Gunesli!☀️")
elif 40 > tempC and not gunesli:
    print("Hava Sicak ve Karanlik!🍃")
else:
    print("Lutfen Anlamli Bir Sicaklik Birimi Girin!")
    exit
    
print(f"Hava ayni zamanda: C: {tempC}, F {tempF}, K {tempK} Derece!")
input("")
    



