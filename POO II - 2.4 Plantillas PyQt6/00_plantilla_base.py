# Plantilla base · PyQt6 · POO II · TEC Azuay
# Copie este archivo para los retos o para un ejercicio nuevo.

import sys
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QLabel,
                             QLineEdit, QTextEdit, QComboBox, QCheckBox,
                             QRadioButton, QPushButton, QTableWidget,
                             QTableWidgetItem, QMessageBox,
                             QVBoxLayout, QHBoxLayout, QFormLayout)

app = QApplication(sys.argv)
ventana = QMainWindow()
ventana.setWindowTitle("Mi ventana")
ventana.resize(600,700)



contenedor = QWidget()
columna = QVBoxLayout()


# ================= ESCRIBA AQUÍ ==================
# 1. Cree los componentes
# 2. Agréguelos a la columna (addWidget) o meta otros layouts (addLayout)
# 3. Escriba las funciones y conéctelas con clicked.connect(funcion)

lbl_titulo = QLabel("SISTEMA DE REGISTRO DE PERSONAS")
columna.addWidget(lbl_titulo)

formulario = QFormLayout()
lHorizontal = QHBoxLayout()
txt_nombre = QLineEdit()
txt_apellido = QLineEdit()
txt_cedula = QLineEdit()
txt_ceular = QLineEdit()
txt_direccion = QTextEdit()
txt_direccion.setPlaceholderText("Ingrese la dirección")
txt_direccion.setMaximumHeight(100)
fila_genero = QHBoxLayout()
rb_masculino = QRadioButton("Masculino")
rb_femenino = QRadioButton("Femenino")
chk_terminos = QCheckBox("Acepto terminos y condiciones")
tabla = QTableWidget(0, 8) 
tabla.setHorizontalHeaderLabels(["Nombre", "Apellido", "Cédula", "Celular", "Dirección", "Estado civil", "Género", "Términos"])

btn_guardar = QPushButton("Guardar")
btn_limpiar = QPushButton("Limpiar")
cbx_estado_civil = QComboBox()
cbx_estado_civil.addItems(["Seleccione opción", "Soltero", "Casado", "Divorciado", "Viudo"])

formulario.addRow("Nombre: ", txt_nombre)
formulario.addRow("Apellido: ", txt_apellido)
formulario.addRow("Cédula: ", txt_cedula)
formulario.addRow("Celular: ", txt_ceular)  
formulario.addRow("Dirección: ", txt_direccion)
formulario.addRow("Estado civil: ", cbx_estado_civil)
formulario.addRow("Género: ", fila_genero)
fila_genero.addWidget(rb_masculino)
fila_genero.addWidget(rb_femenino)


def guardar():
    nombre = txt_nombre.text()
    apellido = txt_apellido.text()
    cedula = txt_cedula.text()
    celular = txt_ceular.text()
    direccion = txt_direccion.toPlainText()
    estado_civil = cbx_estado_civil.currentText()
    
    if rb_masculino.isChecked():
        genero = "Masculino"
    elif rb_femenino.isChecked():
        genero = "Femenino"
    else:
        genero = "No especificado"
        
    terminos = "Sí" if chk_terminos.isChecked() else "No"

    QMessageBox.information(ventana, "Información", f"Datos guardados:\nNombre: {nombre}\nApellido: {apellido}\nCédula: {cedula}\nCelular: {celular}\nDirección: {direccion}\nEstado civil: {estado_civil}\nGénero: {genero}\nTérminos: {terminos}")

    fila = tabla.rowCount()
    tabla.insertRow(fila)
    tabla.setItem(fila, 0, QTableWidgetItem(nombre))
    tabla.setItem(fila, 1, QTableWidgetItem(apellido))
    tabla.setItem(fila, 2, QTableWidgetItem(cedula))
    tabla.setItem(fila, 3, QTableWidgetItem(celular))
    tabla.setItem(fila, 4, QTableWidgetItem(direccion))
    tabla.setItem(fila, 5, QTableWidgetItem(estado_civil))
    tabla.setItem(fila, 6, QTableWidgetItem(genero))
    tabla.setItem(fila, 7, QTableWidgetItem(terminos))

    limpiar()


def limpiar ():
    txt_nombre.clear()
    txt_apellido.clear()
    txt_cedula.clear()
    txt_ceular.clear()
    txt_direccion.clear()
    cbx_estado_civil.setCurrentIndex(0)
    rb_masculino.setAutoExclusive(False)
    rb_femenino.setAutoExclusive(False)
    rb_masculino.setChecked(False)
    rb_femenino.setChecked(False)
    rb_masculino.setAutoExclusive(True)
    rb_femenino.setAutoExclusive(True)
    
    chk_terminos.setChecked(False)

    QMessageBox.warning(ventana, "Advertencia", "Formulario limpio")

btn_guardar.clicked.connect(guardar)
btn_limpiar.clicked.connect(limpiar)

lHorizontal.addWidget(btn_guardar)
lHorizontal.addWidget(btn_limpiar)
columna.addLayout(formulario) 
columna.addWidget(chk_terminos) 
columna.addLayout(lHorizontal)
columna.addWidget(tabla)
# ================================================

contenedor.setLayout(columna)
ventana.setCentralWidget(contenedor)
ventana.show()
sys.exit(app.exec())
