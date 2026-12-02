from estudiante import Estudiante
from docente import Docente

estudiantes = [
    Estudiante("Santiago", "Brito", "0107434227", "0960785864", "arielbrito824@gmail.com", 20, "Av.Loja", "TDSU", [8, 7, 9, 6, 9]),
    Estudiante("Camila", "Mendoza", "0105829341", "0984512369", "camila.mendoza02@gmail.com", 19, "Av. Remigio Crespo", "TDSU", [9, 8, 10, 7, 9]),
    Estudiante("Mateo", "Cárdenas", "0106194825", "0993247810", "mcardenas.dev@gmail.com", 21, "Av. España", "TDSU", [7, 8, 8, 9, 7]),
    Estudiante("Valentina", "Peralta", "0107931048", "0978654123", "vale.peralta99@gmail.com", 20, "Av. Solano", "TDSU", [10, 9, 9, 8, 10]),
    Estudiante("Sebastián", "Ochoa", "0104672519", "0951428976", "sebas.ochoa14@gmail.com", 22, "Av. Ordóñez Lasso", "TDSU", [6, 7, 8, 7, 8])
]

docentes = [
    Docente("Veronica", "Chimbo", "0103482915", "0991234567", "veronica.chimbo@tecazuay.edu.ec", 38, "Av. Don Bosco", "Programación Orientada a Objetos", 40),
    Docente("Veronica", "Segarra", "0104192837", "0987654321", "veronica.segarra@tecazuay.edu.ec", 42, "Av. Paucarbamba", "Base de Datos", 36),
    Docente("Diana", "Romero", "0102938475", "0998765432", "diana.romero@tecazuay.edu.ec", 45, "Av. Américas", "Estructura de Datos", 32),
    Docente("Carmen", "Tacuri", "0105123984", "0983216549", "carmen.tacuri@tecazuay.edu.ec", 34, "Av. 12 de Abril", "Desarrollo Web", 40),
    Docente("Iliana", "Tinaco", "0103847261", "0994567890", "iliana.tinaco@tecazuay.edu.ec", 40, "Av. Hurtado de Mendoza", "Redes y Conectividad", 30)
]

for est in estudiantes:
    print(est.promedio())
    print(est.validad_edad())
    print(est)

for doc in docentes:
    doc.calcular_salario()
    print(doc.validad_edad())
    print(doc)