from modules.screening import ScreeningModule

screen = ScreeningModule()

print(screen.handle(""))         # greeting
print(screen.handle("yes"))
print(screen.handle("John Doe"))
print(screen.handle("john@gmail.com"))
print(screen.handle("9999999999"))
print(screen.handle("2"))
print(screen.handle("Python Developer"))
print(screen.handle("Chennai"))
print(screen.handle("Python, Django"))
