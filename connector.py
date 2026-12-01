
from mysql.connector import connect


class MySqlConnection:

    _instance = None

    _procedures = {
        "insert": {
            "Payer": "insertPayer",
            "Unity": "insertUnity",
            "CondominiumPayment": "insertCondominiumPayment"
        },
        "delete": {
            "Payer": "deletePayer",
            "Unity": "deleteUnity",
            "CondominiumPayment": "deleteCondominiumPayment"
        }
    }

    # Ordem EXATA dos parâmetros das procedures
    _insert_fields = {
        "Payer": (
            "firstName",
            "lastName",
            "email",
            "phone"
        ),
        "Unity": (
            "location",
        ),
        "CondominiumPayment": (
            "paymentDate",
            "comprovante",
            "yearRef",
            "monthRef",
            "payer",
            "unity"
        )
    }

    _allowed_tables = {
        "Payer",
        "Unity",
        "CondominiumPayment"
    }

    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self, host: str, password: str, db: str = "db_m3"):
        if hasattr(self, "_initialized"):
            return

        self._connection = connect(
            host=host,
            user="app_user",
            password=password,
            database=db
        )

        self._initialized = True

    def get_connection(self):
        return self._connection

    def get_cursor(self):
        return self._connection.cursor()

    def insert(self, tableName: str, **kwargs):
        procedure = self._procedures["insert"].get(tableName)
        fields = self._insert_fields.get(tableName)

        if procedure is None or fields is None:
            raise ValueError(f"Tabela não permitida: {tableName}")

        missing = [field for field in fields if field not in kwargs]

        if missing:
            raise ValueError(f"Campos obrigatórios ausentes: {missing}")

        params = tuple(kwargs[field] for field in fields)

        cursor = self.get_cursor()

        try:
            cursor.callproc(procedure, params)
            self._connection.commit()

        except Exception:
            self._connection.rollback()
            raise

        finally:
            cursor.close()

    def delete(self, tableName: str, deleteRef: int):
        procedure = self._procedures["delete"].get(tableName)

        if procedure is None:
            raise ValueError(f"Tabela não permitida: {tableName}")

        cursor = self.get_cursor()

        try:
            cursor.callproc(procedure, (deleteRef,))
            self._connection.commit()

        except Exception:
            self._connection.rollback()
            raise

        finally:
            cursor.close()

    def select(self, tableName: str):
        if tableName not in self._allowed_tables:
            raise ValueError(f"Tabela não permitida: {tableName}")

        cursor = self.get_cursor()

        try:
            cursor.execute(f"SELECT * FROM `{tableName}`")
            return cursor.fetchall()

        finally:
            cursor.close()

    def downloadComprovante(self, cpId: int, output_path: str):
        cursor = self.get_cursor()

        try:
            cursor.execute(
                """
                SELECT comprovante
                FROM CondominiumPayment
                WHERE cpId = %s
                """,
                (cpId,)
            )

            result = cursor.fetchone()

            if result is None or result[0] is None: # type: ignore
                return False

            with open(output_path, "wb") as file:
                file.write(result[0]) # type: ignore

            return True

        finally:
            cursor.close()

    def listPayments(self):
        cursor = self.get_cursor()

        try:
            cursor.execute("""
                SELECT
                    cp.cpId,
                    cp.unity,
                    CONCAT(p.firstName, ' ', p.lastName) AS payerName,
                    cp.paymentDate,
                    cp.comprovante,
                    cp.yearRef,
                    cp.monthRef,
                    cp.registerDate
                FROM CondominiumPayment cp
                JOIN Payer p
                    ON cp.payer = p.numIdentificator
                ORDER BY
                    cp.yearRef,
                    cp.monthRef
            """)

            return cursor.fetchall()

        finally:
            cursor.close()
