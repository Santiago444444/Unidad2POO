class Persona:
    def __init__(self, nombre, apellido, cedula, celular, correo, edad, direccion):
        self.nombre = nombre
        self.apellido = apellido
        self.cedula = cedula 
        self.celular = celular 
        self.correo = correo
        self.edad = edad
        self.direccion = direccion

    def validad_edad (self):
        if self.edad >= 18:
            print ("Es mayor de edad")
        else:
            print("Es menor de edad")


    def __str__ (self):
        return f"nombre : {self.nombre} apellido: {self.apellido} cedula: {self.cedula} celular: {self.celular} correo: {self.correo} edad: {self.edad} direccion: {self.direccion}"