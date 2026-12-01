
from connector import MySqlConnection
from pathlib import Path
from constants import *


class CLI:

    def __init__(self):
        self.db = MySqlConnection(
            host="localhost",
            password="op2123",
            db="db-m3"
        )

    def openAsUri(self, path: str):
        file = Path(path)

        if not file.is_file():
            print("Arquivo não encontrado.")
            return False

        from webbrowser import open as open_browser
        return open_browser(file.resolve().as_uri())

    def insert_record(self, tableName: str):

        try:
            if tableName == "Payer":
                firstName = input("Nome: ").strip()
                lastName = input("Sobrenome: ").strip()
                email = input("E-mail: ").strip()
                phone = input("Telefone: ").strip()

                self.db.insert(
                    "Payer",
                    firstName=firstName,
                    lastName=lastName,
                    email=email,
                    phone=phone
                )

            elif tableName == "Unity":
                location = input("Localização da unidade: ").strip()

                self.db.insert(
                    "Unity",
                    location=location
                )

            elif tableName == "CondominiumPayment":

                paymentDate = input(
                    "Data do pagamento (AAAA-MM-DD): "
                ).strip()

                pdf_path = input(
                    "Caminho do comprovante PDF (opcional): "
                ).strip()

                comprovante = None

                if pdf_path:
                    file = Path(pdf_path)

                    if not file.is_file():
                        raise FileNotFoundError(
                            "Arquivo de comprovante não encontrado."
                        )

                    if file.suffix.lower() != ".pdf":
                        raise ValueError(
                            "O arquivo informado precisa ser PDF."
                        )

                    with file.open("rb") as pdf:
                        comprovante = pdf.read()

                yearRef = int(input("Ano de referência: "))
                monthRef = int(input("Mês de referência: "))

                if not 1 <= monthRef <= 12:
                    raise ValueError("O mês deve estar entre 1 e 12.")

                print("\n===== PAGADORES DISPONÍVEIS =====")

                for record in self.db.select("Payer")[:10]:
                    print(f"ID: {record[0]} | Nome: {record[1]} {record[2]}") # type: ignore

                payer = int(input("\nID do pagador: "))

                print("\n===== UNIDADES DISPONÍVEIS =====")

                for record in self.db.select("Unity")[:10]:
                    print(f"ID: {record[0]} | Localização: {record[1]}") # type: ignore

                unity = int(input("\nID da unidade: "))

                self.db.insert(
                    "CondominiumPayment",
                    paymentDate=paymentDate,
                    comprovante=comprovante,
                    yearRef=yearRef,
                    monthRef=monthRef,
                    payer=payer,
                    unity=unity
                )

            else:
                raise ValueError("Tabela não reconhecida.")

            print("\nRegistro inserido com sucesso!")

        except (ValueError, FileNotFoundError) as e:
            print(f"\nErro: {e}")

        except Exception as e:
            print(f"\nErro ao inserir registro: {e}")

    def delete_record(self, tableName: str):

        try:
            if tableName == "Payer":
                deleteRef = int(input("Identificador do pagador: "))

            elif tableName == "Unity":
                deleteRef = int(input("Identificador da unidade: "))

            elif tableName == "CondominiumPayment":
                deleteRef = int(input("Código do pagamento: "))

            else:
                raise ValueError("Tabela não reconhecida.")

            self.db.delete(tableName, deleteRef)

            print("\nRegistro removido com sucesso!")

        except ValueError as e:
            print(f"\nErro: {e}")

        except Exception as e:
            print(f"\nErro ao remover registro: {e}")

    def list_records(self, tableName: str):

        try:
            records = self.db.select(tableName)

            if not records:
                print("\nNenhum registro encontrado.")
                return

            print(f"\n===== {tableName.upper()} =====")

            for record in records:
                print(record)

        except Exception as e:
            print(f"\nErro ao listar registros: {e}")

    def list_payments(self):

        try:
            payments = self.db.listPayments()

            if not payments:
                print("\nNenhum pagamento encontrado.")
                return

            print("\n===== PAGAMENTOS =====")

            for payment in payments[:10]:
                (
                    cpId,
                    unity,
                    payerName,
                    paymentDate,
                    comprovante,
                    yearRef,
                    monthRef,
                    registerDate
                ) = payment

                print(f"""
Código: {cpId}
Unidade: {unity}
Pagador: {payerName}
Data do pagamento: {paymentDate}
Comprovante: {"Disponível" if comprovante else "Não disponível"}
Ano de referência: {yearRef}
Mês de referência: {monthRef}
Data de registro: {registerDate}
------------------------------
""")

        except Exception as e:
            print(f"\nErro ao listar pagamentos: {e}")

    def download_receipt(self):

        try:
            cpId = int(input("Código do pagamento: "))

            output_path = input(
                "Caminho para salvar o comprovante "
                "(ex.: comprovante.pdf): "
            ).strip()

            if not output_path:
                output_path = "comprovante.pdf"

            if self.db.downloadComprovante(cpId, output_path):
                print("\nComprovante baixado com sucesso!")
                self.openAsUri(output_path)

            else:
                print("\nComprovante não encontrado.")

        except ValueError as e:
            print(f"\nErro: {e}")

        except Exception as e:
            print(f"\nErro ao baixar comprovante: {e}")

    def manage_menu(self, tableName: str, menu: str):

        while True:
            print(menu)

            option = input("Escolha uma opção: ").strip()

            if option == "1":
                self.insert_record(tableName)

            elif option == "2":
                self.delete_record(tableName)

            elif option == "3":
                self.list_records(tableName)

            elif option == "0":
                break

            else:
                print("\nOpção inválida.")

    def run(self):

        while True:
            print(MENU)

            option = input("Escolha uma opção: ").strip()

            if option == "1":
                self.manage_menu("Payer", PAYERS)

            elif option == "2":
                self.manage_menu("Unity", UNITS)

            elif option == "3":
                self.manage_menu("CondominiumPayment", PAYMENTS)

            elif option == "4":
                self.download_receipt()

            elif option == "5":
                self.list_payments()

            elif option == "0":
                print("\nEncerrando o sistema...")
                break

            else:
                print("\nOpção inválida.")
