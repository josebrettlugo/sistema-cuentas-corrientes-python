README - EVALUACIÓN SUMATIVA UNIDAD 3
PROGRAMACIÓN APLICADA - PYTHON

Archivo principal:
cuentas_corrientes.py

============================================================
1. DESCRIPCIÓN DEL PROYECTO
============================================================

Este programa implementa un sistema básico de administración de cuentas
corrientes utilizando Python y una base de datos SQLite.

La aplicación permite:

- Registrar nuevas cuentas corrientes.
- Realizar abonos.
- Realizar cargos validando el saldo disponible.
- Registrar cada movimiento con la fecha actual.
- Exportar los movimientos de una cuenta a un archivo Excel (.xlsx).
- Generar un reporte binario de las cuentas corrientes.
- Excluir el campo Clave del reporte binario.
- Validar datos numéricos ingresados por el usuario.
- Validar campos de texto vacíos.
- Validar fechas en formato YYYY-MM-DD.
- Validar que la fecha "desde" no sea posterior a la fecha "hasta".
- Evitar cierres inesperados por errores de ingreso de datos.

El programa funciona mediante un menú interactivo en consola.

============================================================
2. REQUERIMIENTOS IMPLEMENTADOS
============================================================

REQ01 - MODIFICACIÓN DE LAS TABLAS

El programa crea la base de datos:

banco.db

Tabla CtaCte:
- numeroCtaCte: INTEGER, clave primaria.
- rutTitularCta: TEXT NOT NULL.
- nomTitularCta: TEXT NOT NULL.
- saldoCta: INTEGER NOT NULL.
- Clave: TEXT NOT NULL.

Tabla Movimientos:
- idMovimiento: INTEGER, clave primaria autoincremental.
- numCtaCte: INTEGER NOT NULL.
- tipoMovimiento: BIT NOT NULL.
- monto: INTEGER NOT NULL.
- Fecha: DATE NOT NULL.

La tabla Movimientos utiliza numCtaCte como clave foránea relacionada con
numeroCtaCte de la tabla CtaCte.

------------------------------------------------------------
REQ02 - REGISTRO DE FECHA EN ABONOS Y CARGOS
------------------------------------------------------------

Los métodos abonar() y cargar() registran automáticamente la fecha actual
cada vez que se realiza una operación.

La fecha se obtiene mediante:

datetime.date.today().isoformat()

Formato utilizado:

YYYY-MM-DD

En los movimientos:

1 = Abono
0 = Cargo

------------------------------------------------------------
REQ03 - EXPORTACIÓN DE MOVIMIENTOS A EXCEL
------------------------------------------------------------

La función:

exportar_movimientos(num_cuenta, fecha_desde, fecha_hasta)

recibe:

- Número de cuenta corriente.
- Fecha desde.
- Fecha hasta.

La función consulta la base de datos y recupera únicamente los movimientos
correspondientes a la cuenta y al rango de fechas seleccionado.

El archivo generado tiene el formato:

Movimientos_NUMEROCUENTA.xlsx

El reporte contiene:

- ID Movimiento.
- N° Cuenta.
- Tipo de movimiento.
- Monto.
- Fecha.

Para generar el archivo Excel se utiliza la librería openpyxl.

------------------------------------------------------------
REQ04 - REPORTE BINARIO DE CUENTAS
------------------------------------------------------------

La función:

reporte_cuentas()

consulta todos los registros de la tabla CtaCte y genera el archivo:

reporte_cuentas.dat

El archivo es generado en formato binario mediante el módulo pickle.

Por requerimiento de la evaluación, el campo Clave NO se incluye en el
reporte.

Los datos incluidos son:

- numeroCtaCte
- rutTitularCta
- nomTitularCta
- saldoCta

============================================================
3. DISEÑO ITERATIVO Y MEJORAS REALIZADAS
============================================================

El programa incorpora mejoras realizadas después de probar su funcionamiento.

PRIMERA ITERACIÓN

Durante las pruebas se detectó que si el usuario ingresaba un dato incorrecto,
por ejemplo una letra en vez de un número en el campo "Número de Cuenta",
el programa podía finalizar mostrando un error en la consola.

Para mejorar esta situación se implementaron las funciones:

- solicitar_entero()
- solicitar_texto()
- solicitar_fecha()

Estas funciones revisan los datos antes de continuar y vuelven a solicitar
la información cuando el usuario comete un error.

Esto permite que el programa continúe funcionando sin cerrarse inesperadamente.

SEGUNDA ITERACIÓN

Durante las pruebas de exportación de movimientos a Excel se detectó que el
usuario podía ingresar una fecha "desde" posterior a la fecha "hasta".

Esto podía producir un reporte vacío sin una explicación clara.

Para resolverlo se implementó la función:

solicitar_rango_fechas()

La función verifica que:

fecha_desde <= fecha_hasta

Si las fechas están invertidas, informa el problema y vuelve a solicitar el
rango antes de generar el reporte.

Estas mejoras buscan aumentar la usabilidad, la claridad y la tolerancia a
errores del sistema.

============================================================
4. FUNCIONES DEL PROGRAMA
============================================================

conectar_db()
Conecta el programa con la base de datos SQLite banco.db.

crear_tablas()
Crea las tablas CtaCte y Movimientos si todavía no existen.

abonar(num_cuenta, monto)
Aumenta el saldo de una cuenta corriente y registra el movimiento junto con
la fecha actual.

cargar(num_cuenta, monto)
Consulta el saldo disponible. Si existe saldo suficiente, descuenta el monto
y registra el movimiento. Si el saldo es insuficiente o la cuenta no existe,
muestra un mensaje al usuario.

exportar_movimientos(num_cuenta, fecha_desde, fecha_hasta)
Consulta los movimientos existentes dentro de un rango de fechas y los
exporta a un archivo Excel XLSX.

reporte_cuentas()
Genera un archivo binario con los registros de las cuentas corrientes,
excluyendo el campo Clave.

crear_cuenta(num_cuenta, rut, nombre, saldo, clave)
Registra una nueva cuenta corriente en la tabla CtaCte.

solicitar_entero(mensaje, permitir_negativo=False)
Solicita un número entero y controla errores de formato. Por defecto no
permite valores negativos.

solicitar_texto(mensaje)
Solicita un texto y verifica que el campo no quede vacío.

solicitar_fecha(mensaje)
Verifica que la fecha ingresada corresponda a una fecha válida en formato
YYYY-MM-DD.

solicitar_rango_fechas()
Solicita dos fechas y verifica que la fecha inicial no sea posterior a la
fecha final.

menu()
Controla la interacción del usuario con las distintas funciones del sistema.

============================================================
5. TECNOLOGÍAS Y MÓDULOS UTILIZADOS
============================================================

Lenguaje:
Python 3

Módulos de la biblioteca estándar:

sqlite3
Permite crear, consultar y modificar la base de datos SQLite.

datetime
Permite obtener la fecha actual y validar las fechas ingresadas.

pickle
Permite almacenar datos en formato binario.

Módulo externo:

openpyxl
Permite crear y guardar archivos Excel en formato XLSX.

============================================================
6. INSTALACIÓN DE DEPENDENCIAS
============================================================

Python debe estar instalado en el equipo.

Para instalar openpyxl, ejecutar en una terminal:

pip install openpyxl

Los módulos sqlite3, datetime y pickle forman parte de Python y no requieren
instalación adicional.

============================================================
7. EJECUCIÓN DEL PROGRAMA
============================================================

Desde una terminal, ubicarse en la carpeta donde está almacenado el archivo:

cuentas_corrientes.py

Ejecutar:

python cuentas_corrientes.py

Dependiendo de la instalación de Python también puede utilizarse:

python3 cuentas_corrientes.py

============================================================
8. MENÚ PRINCIPAL
============================================================

Al iniciar el programa se presenta:

--- MENÚ PRINCIPAL ---

1. Registrar nueva Cuenta Corriente
2. Realizar Abono
3. Realizar Cargo
4. Exportar Movimientos a Excel (REQ03)
5. Generar Reporte Binario de Cuentas (REQ04)
6. Salir

============================================================
9. VALIDACIONES IMPLEMENTADAS
============================================================

El programa incluye las siguientes validaciones:

- Los campos numéricos deben contener números enteros.
- Los valores negativos se rechazan por defecto.
- Los campos de texto no pueden quedar vacíos.
- Las fechas deben ser fechas reales.
- Las fechas deben ingresarse en formato YYYY-MM-DD.
- La fecha "desde" no puede ser posterior a la fecha "hasta".
- Para realizar un cargo debe existir saldo suficiente.
- Si se selecciona una opción de menú incorrecta, el programa informa el
  error y permite volver a intentar.

============================================================
10. ARCHIVOS GENERADOS
============================================================

banco.db

Base de datos SQLite donde se almacenan las cuentas y movimientos.

Movimientos_NUMEROCUENTA.xlsx

Archivo Excel generado al utilizar la opción de exportar movimientos.

reporte_cuentas.dat

Archivo binario generado con las cuentas corrientes, sin incluir el campo
Clave.

============================================================
11. EJEMPLO DE USO
============================================================

Ejemplo de registro de cuenta:

Número de Cuenta: 1001
RUT Titular: 12345678-9
Nombre Titular: Usuario Ejemplo
Saldo Inicial: 100000
Clave: 1234

Ejemplo de abono:

Número de Cuenta: 1001
Monto a abonar: 50000

Ejemplo de cargo:

Número de Cuenta: 1001
Monto a cargar: 20000

Ejemplo de exportación:

Número de Cuenta: 1001
Fecha desde (YYYY-MM-DD): 2026-08-01
Fecha hasta (YYYY-MM-DD): 2026-08-31

Archivo generado:

Movimientos_1001.xlsx

============================================================
12. OBSERVACIONES TÉCNICAS
============================================================

El programa utiliza:

CREATE TABLE IF NOT EXISTS

Por esta razón, si existe una base banco.db creada con una versión anterior
del proyecto que no tenga los campos Clave o Fecha, SQLite no modificará
automáticamente las tablas existentes.

Para probar el programa con la estructura actualizada se recomienda utilizar
una base de datos nueva o respaldar/eliminar la base anterior antes de ejecutar
esta versión.

La clave se almacena como TEXT debido al requerimiento académico de la
evaluación. En una aplicación bancaria real, las contraseñas no deberían
almacenarse en texto plano, sino mediante mecanismos seguros de hash.

Este programa fue desarrollado con fines académicos y funciona como una
aplicación de consola.

============================================================
13. INTEGRANTES
============================================================

- José Brett
- Luis López
- Matías Lagos

Asignatura: Programación Aplicada
Evaluación: Evaluación Sumativa Unidad 3
Lenguaje: Python

============================================================
14. CÓDIGO FUENTE COMPLETO
============================================================

import sqlite3
import datetime
import pickle
import openpyxl


# ----------------------------------------------------------------------
# Nota de diseño iterativo:
#
# Primera iteración: al probar el programa nos dimos cuenta de que si
# el usuario se equivocaba al escribir un dato (por ejemplo, poner una
# letra en vez de un número en "Número de Cuenta"), el programa se
# cerraba de golpe con un error feo en la consola. Por eso armamos las
# funciones solicitar_entero(), solicitar_texto() y solicitar_fecha(),
# que revisan lo que el usuario escribe antes de seguir y piden el
# dato de nuevo si algo está mal, en vez de romperse.
#
# Segunda iteración: probando la opción de exportar movimientos a
# Excel nos dimos cuenta de que si alguien ingresaba la fecha "desde"
# más tarde que la fecha "hasta" por error, el reporte salía vacío y
# no había ninguna explicación de por qué. Agregamos entonces
# solicitar_rango_fechas(), que revisa que el orden de las fechas
# tenga sentido y avisa al usuario si se equivocó, antes de generar
# el reporte.
# ----------------------------------------------------------------------


# Conexión a la base de datos SQLite
def conectar_db():
    return sqlite3.connect("banco.db")


# REQ01: Modifica el método que crea las tablas
def crear_tablas():
    with conectar_db() as conn:
        cursor = conn.cursor()

        # Tabla CtaCte con el campo Clave (Text)
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS CtaCte (
                numeroCtaCte INTEGER PRIMARY KEY,
                rutTitularCta TEXT NOT NULL,
                nomTitularCta TEXT NOT NULL,
                saldoCta INTEGER NOT NULL,
                Clave TEXT NOT NULL
            )
        """)

        # Tabla de movimientos con el campo Fecha (Date)
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS Movimientos (
                idMovimiento INTEGER PRIMARY KEY AUTOINCREMENT,
                numCtaCte INTEGER NOT NULL,
                tipoMovimiento BIT NOT NULL,
                monto INTEGER NOT NULL,
                Fecha DATE NOT NULL,
                FOREIGN KEY (numCtaCte) REFERENCES CtaCte(numeroCtaCte)
            )
        """)
        conn.commit()


# REQ02: metodo para Abonar y Cargar registrando la fecha actual
def abonar(num_cuenta, monto):
    fecha_actual = datetime.date.today().isoformat()
    with conectar_db() as conn:
        cursor = conn.cursor()
        cursor.execute("UPDATE CtaCte SET saldoCta = saldoCta + ? WHERE numeroCtaCte = ?", (monto, num_cuenta))
        cursor.execute("""
            INSERT INTO Movimientos (numCtaCte, tipoMovimiento, monto, Fecha)
            VALUES (?, 1, ?, ?)
        """, (num_cuenta, monto, fecha_actual))
        conn.commit()
    print("Abono realizado con éxito.")


def cargar(num_cuenta, monto):
    fecha_actual = datetime.date.today().isoformat()
    with conectar_db() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT saldoCta FROM CtaCte WHERE numeroCtaCte = ?", (num_cuenta,))
        res = cursor.fetchone()
        if res and res[0] >= monto:
            cursor.execute("UPDATE CtaCte SET saldoCta = saldoCta - ? WHERE numeroCtaCte = ?", (monto, num_cuenta))
            cursor.execute("""
                INSERT INTO Movimientos (numCtaCte, tipoMovimiento, monto, Fecha)
                VALUES (?, 0, ?, ?)
            """, (num_cuenta, monto, fecha_actual))
            conn.commit()
            print("Cargo realizado con éxito.")
        else:
            print("Saldo insuficiente o cuenta no encontrada.")


# REQ03: Exportar Movimientos a Excel (XLSX) dentro de un rango de fechas
def exportar_movimientos(num_cuenta, fecha_desde, fecha_hasta):
    with conectar_db() as conn:
        cursor = conn.cursor()
        cursor.execute("""
            SELECT idMovimiento, numCtaCte, tipoMovimiento, monto, Fecha
            FROM Movimientos
            WHERE numCtaCte = ? AND Fecha BETWEEN ? AND ?
        """, (num_cuenta, fecha_desde, fecha_hasta))
        movimientos = cursor.fetchall()

    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Movimientos"
    ws.append(["ID Movimiento", "N° Cuenta", "Tipo (1=Abono, 0=Cargo)", "Monto", "Fecha"])

    for row in movimientos:
        ws.append(list(row))

    nombre_archivo = f"Movimientos_{num_cuenta}.xlsx"
    wb.save(nombre_archivo)
    print(f"Reporte exportado exitosamente como '{nombre_archivo}'.")


# REQ04: Reporte Cuentas en archivo Binario (Excluyendo el campo Clave)
def reporte_cuentas():
    with conectar_db() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT numeroCtaCte, rutTitularCta, nomTitularCta, saldoCta FROM CtaCte")
        cuentas = cursor.fetchall()

    lista_cuentas = []
    for fila in cuentas:
        lista_cuentas.append({
            "numeroCtaCte": fila[0],
            "rutTitularCta": fila[1],
            "nomTitularCta": fila[2],
            "saldoCta": fila[3]
        })

    with open("reporte_cuentas.dat", "wb") as f:
        pickle.dump(lista_cuentas, f)

    print("Reporte binario generado exitosamente como 'reporte_cuentas.dat' (campo Clave excluido).")


# Función auxiliar para registrar las1 cuentas
def crear_cuenta(num_cuenta, rut, nombre, saldo, clave):
    with conectar_db() as conn:
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO CtaCte (numeroCtaCte, rutTitularCta, nomTitularCta, saldoCta, Clave)
            VALUES (?, ?, ?, ?, ?)
        """, (num_cuenta, rut, nombre, saldo, clave))
        conn.commit()
    print("Cuenta registrada exitosamente.")


def solicitar_entero(mensaje, permitir_negativo=False):
    """Solicita un número entero al usuario, validando el formato.

    Repite la solicitud hasta recibir un entero válido. Si permitir_negativo
    es False (por defecto), también rechaza valores negativos.
    """
    while True:
        entrada = input(mensaje)
        try:
            valor = int(entrada)
            if not permitir_negativo and valor < 0:
                print("  El valor no puede ser negativo. Intente nuevamente.")
                continue
            return valor
        except ValueError:
            print(" Debe ingresar un número entero válido. Intente nuevamente.")


def solicitar_texto(mensaje):
    """Solicita un texto al usuario, validando que no esté vacío."""
    while True:
        entrada = input(mensaje).strip()
        if entrada:
            return entrada
        print(" Este campo no puede estar vacío. Intente nuevamente.")


def solicitar_fecha(mensaje):
    """Solicita una fecha en formato YYYY-MM-DD, validando su formato."""
    while True:
        entrada = input(mensaje).strip()
        try:
            datetime.date.fromisoformat(entrada)
            return entrada
        except ValueError:
            print("  Formato de fecha inválido. Use YYYY-MM-DD (ej. 2026-08-28).")


def solicitar_rango_fechas():
    """Solicita un rango de fechas válido (desde <= hasta).

    Si el usuario ingresa las fechas invertidas, se le avisa y se le
    pide que las corrija, en vez de generar un reporte vacío sin
    explicación.
    """
    while True:
        desde = solicitar_fecha("Fecha desde (YYYY-MM-DD): ")
        hasta = solicitar_fecha("Fecha hasta (YYYY-MM-DD): ")
        if desde > hasta:
            print(" La fecha 'desde' no puede ser posterior a la fecha 'hasta'. Intente nuevamente.")
            continue
        return desde, hasta


# Menú Interactivo
def menu():
    crear_tablas()
    while True:
        print("\n--- MENÚ PRINCIPAL ---")
        print("1. Registrar nueva Cuenta Corriente")
        print("2. Realizar Abono")
        print("3. Realizar Cargo")
        print("4. Exportar Movimientos a Excel (REQ03)")
        print("5. Generar Reporte Binario de Cuentas (REQ04)")
        print("6. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            num = solicitar_entero("Número de Cuenta: ")
            rut = solicitar_texto("RUT Titular: ")
            nom = solicitar_texto("Nombre Titular: ")
            saldo = solicitar_entero("Saldo Inicial: ")
            clave = solicitar_texto("Clave: ")
            crear_cuenta(num, rut, nom, saldo, clave)
        elif opcion == "2":
            num = solicitar_entero("Número de Cuenta: ")
            monto = solicitar_entero("Monto a abonar: ")
            abonar(num, monto)
        elif opcion == "3":
            num = solicitar_entero("Número de Cuenta: ")
            monto = solicitar_entero("Monto a cargar: ")
            cargar(num, monto)
        elif opcion == "4":
            num = solicitar_entero("Número de Cuenta: ")
            desde, hasta = solicitar_rango_fechas()
            exportar_movimientos(num, desde, hasta)
        elif opcion == "5":
            reporte_cuentas()
        elif opcion == "6":
            print("Saliendo del sistema...")
            break
        else:
            print("Opción inválida. Intente de nuevo.")


if __name__ == "__main__":
    menu()


============================================================
AUTORÍA
============================================================
Trabajo en equipo de la asignatura Programación Aplicada (IPSS):
José Brett Lugo, Luis López y Matías Lagos.
