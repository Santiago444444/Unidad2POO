import sys
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QLabel,
                             QLineEdit, QTextEdit, QComboBox, QCheckBox,
                             QRadioButton, QPushButton, QTableWidget,
                             QTableWidgetItem, QMessageBox,
                             QVBoxLayout, QHBoxLayout, QFormLayout)

app = QApplication(sys.argv)
ventana = QMainWindow()
ventana.setWindowTitle("Cooperativa - Registro de Socios")
ventana.resize(750, 650)

contenedor = QWidget()
columna = QVBoxLayout()

lbl_titulo = QLabel("REGISTRO DE SOCIOS")
columna.addWidget(lbl_titulo)

txt_cedula = QLineEdit()
txt_cedula.setPlaceholderText("Ingrese la cédula")
txt_nombre = QLineEdit()
txt_nombre.setPlaceholderText("Ingrese el nombre")
txt_telefono = QLineEdit()
txt_telefono.setPlaceholderText("Ingrese el teléfono")
txt_direccion = QTextEdit()
txt_direccion.setPlaceholderText("Ingrese la dirección")
txt_direccion.setMaximumHeight(60)
cmb_tipo = QComboBox()
cmb_tipo.addItems(["Ahorros", "Corriente"])
fila_genero = QHBoxLayout()
rb_masculino = QRadioButton("Masculino")
rb_femenino = QRadioButton("Femenino")
fila_genero.addWidget(rb_masculino)
fila_genero.addWidget(rb_femenino)
chk_terminos = QCheckBox("Acepto los términos y condiciones")

formulario = QFormLayout()
formulario.addRow("Cédula:", txt_cedula)
formulario.addRow("Nombre:", txt_nombre)
formulario.addRow("Teléfono:", txt_telefono)
formulario.addRow("Dirección:", txt_direccion)
formulario.addRow("Tipo de cuenta:", cmb_tipo)
formulario.addRow("Género:", fila_genero)

columna.addLayout(formulario)
columna.addWidget(chk_terminos)

fila_botones = QHBoxLayout()
btn_guardar = QPushButton("Guardar socio")
btn_limpiar = QPushButton("Limpiar formulario")
btn_eliminar = QPushButton("Eliminar socio")

fila_botones.addWidget(btn_guardar)
fila_botones.addWidget(btn_limpiar)
fila_botones.addWidget(btn_eliminar)
columna.addLayout(fila_botones)

tabla = QTableWidget(0, 6)
tabla.setHorizontalHeaderLabels(["Cédula", "Nombre", "Tipo de cuenta", "Género", "Dirección", "Teléfono"])
columna.addWidget(tabla)

lbl_total = QLabel("Total de socios registrados: 0")
columna.addWidget(lbl_total)


def guardar_socio():
    cedula = txt_cedula.text()
    nombre = txt_nombre.text()
    telefono = txt_telefono.text()
    direccion = txt_direccion.toPlainText()
    tipo_cuenta = cmb_tipo.currentText()

    if rb_masculino.isChecked():
        genero = "Masculino"
    elif rb_femenino.isChecked():
        genero = "Femenino"
    else:
        genero = ""

    if cedula == "":
        QMessageBox.warning(ventana, "Advertencia", "Ingrese la cédula")
        return

    if len(cedula) != 10 or not cedula.isdigit():
        QMessageBox.warning(ventana, "Advertencia", "La cédula debe tener 10 dígitos numéricos")
        return

    if nombre == "":
        QMessageBox.warning(ventana, "Advertencia", "Ingrese el nombre")
        return

    if telefono == "":
        QMessageBox.warning(ventana, "Advertencia", "Ingrese el teléfono")
        return

    if direccion == "":
        QMessageBox.warning(ventana, "Advertencia", "Ingrese la dirección")
        return

    if genero == "":
        QMessageBox.warning(ventana, "Advertencia", "Seleccione el género")
        return

    if not chk_terminos.isChecked():
        QMessageBox.warning(ventana, "Advertencia", "Debe aceptar los términos y condiciones")
        return

    fila = tabla.rowCount()
    tabla.insertRow(fila)
    tabla.setItem(fila, 0, QTableWidgetItem(cedula))
    tabla.setItem(fila, 1, QTableWidgetItem(nombre))
    tabla.setItem(fila, 2, QTableWidgetItem(tipo_cuenta))
    tabla.setItem(fila, 3, QTableWidgetItem(genero))
    tabla.setItem(fila, 4, QTableWidgetItem(direccion))
    tabla.setItem(fila, 5, QTableWidgetItem(telefono))

    lbl_total.setText(f"Total de socios registrados: {tabla.rowCount()}")
    QMessageBox.information(ventana, "Correcto", "Socio guardado correctamente")
    limpiar_formulario()


def limpiar_formulario():
    txt_cedula.clear()
    txt_nombre.clear()
    txt_telefono.clear()
    txt_direccion.clear()
    cmb_tipo.setCurrentIndex(0)

    rb_masculino.setAutoExclusive(False)
    rb_femenino.setAutoExclusive(False)
    rb_masculino.setChecked(False)
    rb_femenino.setChecked(False)
    rb_masculino.setAutoExclusive(True)
    rb_femenino.setAutoExclusive(True)

    chk_terminos.setChecked(False)


def eliminar_socio():
    fila_actual = tabla.currentRow()
    if fila_actual == -1:
        QMessageBox.warning(ventana, "Advertencia", "Seleccione un socio en la tabla para eliminar")
        return

    tabla.removeRow(fila_actual)
    lbl_total.setText(f"Total de socios registrados: {tabla.rowCount()}")
    QMessageBox.information(ventana, "Correcto", "Socio eliminado correctamente")


btn_guardar.clicked.connect(guardar_socio)
btn_limpiar.clicked.connect(limpiar_formulario)
btn_eliminar.clicked.connect(eliminar_socio)

contenedor.setLayout(columna)
ventana.setCentralWidget(contenedor)
ventana.show()
sys.exit(app.exec())