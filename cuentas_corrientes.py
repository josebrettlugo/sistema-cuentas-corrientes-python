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
