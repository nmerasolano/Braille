import pyttsx3

engine = pyttsx3.init()
engine.setProperty("rate", 150)

print("Bienvenido a tu editor braille accesible.")
engine.say("Bienvenido a tu editor braille accesible.")
engine.runAndWait()

letras_braille = ["A","B","C","D","E","F","G","H","I","J","K","L","M","N","O","P","Q","R","S","T","U","V","W","X","Y","Z"]

print("Las letras braille disponibles son:")
print(", ".join(letras_braille))
engine.say("Las letras braille disponibles son")
for letra in letras_braille:
    engine.say(letra)
engine.runAndWait()

print("Para comenzar, ingresa tu nombre con mayúscula inicial.")
engine.say("Para comenzar, ingresa tu nombre con mayúscula inicial.")
engine.runAndWait()

nombre = input("Ingresa tu nombre, por favor: ")

print(f"Hola {nombre}, bienvenido.")
engine.say(f"Hola {nombre}, bienvenido.")
engine.say(f"Has ingresado {nombre}")
engine.runAndWait()