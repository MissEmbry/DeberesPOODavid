import sys

from PyQt6.QtWidgets import *
from PyQt6.QtGui import QFont

app = QApplication(sys.argv)
ventana = QMainWindow()
ventana.setWindowTitle("Cooperativa — Registro de Socios")
ventana.resize(650, 700)
contenedor = QWidget()
columna = QVBoxLayout()

# -------------------------------------------------------

lbl_titulo = QLabel("Registro de socios")
fuente = QFont("Times New Roman", 24)
lbl_titulo.setFont(fuente)
columna.addWidget(lbl_titulo)
formulario = QFormLayout()
txt_cedula = QLineEdit()
txt_nombre = QLineEdit()
txt_direccion = QTextEdit()
txt_direccion.setPlaceholderText("Ingrese su direccion")
cmb_tipo_cuenta = QComboBox()
fila_generos = QHBoxLayout()
fila_botones = QHBoxLayout()
btn_guardar = QPushButton("Guardar")
btn_limpiar = QPushButton("Limpiar")
rb_femenino = QRadioButton("Femenino")
rb_masculino = QRadioButton("Masculino")
chbx_terminos = QCheckBox("Acepta terminos y condiciones")
cmb_tipo_cuenta.addItems(["Socio comun", "Socio de trabajo", "Socio adherido", "Socio inactivo"])
tabla = QTableWidget(0, 6)
tabla.setHorizontalHeaderLabels(["Cedula", "Nombre", "Direccion", "Tipo de cuenta", "Genero", "Terminos"])

#-------------------------------------------------------
def guardar():
    cedula = txt_cedula.text().strip()
    nombre = txt_nombre.text().strip()
    direccion = txt_direccion.toPlainText().strip()
    tipo_cuenta = cmb_tipo_cuenta.currentText()
    if cedula == "":
        QMessageBox.warning(ventana, "Advertencia", "La cédula no puede estar vacía")
        return
    if not rb_femenino.isChecked() and not rb_masculino.isChecked():
        QMessageBox.warning(ventana, "Advertencia", "Debe seleccionar un género")
        return
    if not chbx_terminos.isChecked():
        QMessageBox.warning(ventana, "Advertencia", "Debe aceptar los términos")
        return
    if rb_femenino.isChecked():
        genero = "Femenino"
    else:
        genero = "Masculino"
    acepto = "Acepto los terminos"
    fila = tabla.rowCount()
    tabla.insertRow(fila)
    tabla.setItem(fila, 0, QTableWidgetItem(cedula))
    tabla.setItem(fila, 1, QTableWidgetItem(nombre))
    tabla.setItem(fila, 2, QTableWidgetItem(direccion))
    tabla.setItem(fila, 3, QTableWidgetItem(tipo_cuenta))
    tabla.setItem(fila, 4, QTableWidgetItem(genero))
    tabla.setItem(fila, 5, QTableWidgetItem(acepto))
    QMessageBox.information(ventana, "Informacion", "Datos guardados correctamente")
    limpiar()
        
def limpiar():
    txt_cedula.clear()
    txt_nombre.clear()
    txt_direccion.clear()
    cmb_tipo_cuenta.setCurrentIndex(0)
    rb_masculino.setChecked(False)
    rb_femenino.setChecked(False)
    chbx_terminos.setChecked(False)
    QMessageBox.information(ventana, "Informacion", "Los campos se limpiaron correctamente.")
    
# -------------------------------------------------------
btn_guardar.clicked.connect(guardar)
btn_limpiar.clicked.connect(limpiar)
formulario.addRow(QLabel("Cedula"), txt_cedula)
formulario.addRow(QLabel("Nombre"), txt_nombre)
formulario.addRow(QLabel("Direccion"), txt_direccion)
formulario.addRow(QLabel("Tipo de cuenta"), cmb_tipo_cuenta)
formulario.addRow(QLabel("Genero"), fila_generos)
formulario.addRow(QLabel("Terminos y condiciones"), chbx_terminos)
formulario.addRow(fila_botones)

columna.addLayout(formulario)
fila_botones.addWidget(btn_guardar)
fila_botones.addWidget(btn_limpiar)
fila_generos.addWidget(rb_femenino)
fila_generos.addWidget(rb_masculino)
columna.addWidget(tabla)

#--------------------------------------------------------

contenedor.setLayout(columna)
ventana.setCentralWidget(contenedor)
ventana.show()
sys.exit(app.exec())