from connector import MySqlConnection
from pathlib import Path
from constants import *
from webbrowser import open
import subprocess
import os

class CLI:

    def __init__(self):
        self.db = MySqlConnection(
            host="localhost",
            password="op2123",
            db="db-m3"
        )

    def clear_console(self):
        subprocess.run(
            "clear" if os.name == "posix" else "cls",
            shell=True,
            check=False,
        )

    def pause(self):
        input("\nPress Enter to continue...")

    def ask(self, prompt: str, clear: bool = True) -> str:
        if clear:
            self.clear_console()
        return input(prompt).strip()

    def openAsUri(self, path: str):
        file = Path(path)

        if not file.is_file():
            print("File not found.")
            return False

        
        return open(file.resolve().as_uri())

    def insert_record(self, tableName: str):

        try:
            if tableName == "Payer":
                firstName = self.ask("First Name: ")
                lastName = self.ask("Last Name: ")
                email = self.ask("E-mail: ")
                phone = self.ask("Phone: ")

                self.db.insert(
                    "Payer",
                    firstName=firstName,
                    lastName=lastName,
                    email=email,
                    phone=phone
                )

            elif tableName == "Unity":
                location = self.ask("Location of the unit: ")

                self.db.insert(
                    "Unity",
                    location=location
                )

            elif tableName == "CondominiumPayment":

                paymentDate = self.ask("Payment date (AAAA-MM-DD): ")

                pdf_path = self.ask("Path to the PDF receipt (optional): ")

                comprovante = None

                if pdf_path:
                    file = Path(pdf_path)

                    if not file.is_file():
                        raise FileNotFoundError(
                            f"{file} not found."
                        )

                    if file.suffix.lower() != ".pdf":
                        raise ValueError(
                            f"The {file.name} file must be a PDF."
                        )

                    with file.open("rb") as pdf:
                        comprovante = pdf.read()

                yearRef = int(self.ask("Reference year: "))
                monthRef = int(self.ask("Reference month: "))

                if not 1 <= monthRef <= 12:
                    raise ValueError("The month must be between 1 and 12.")

                print("\n===== AVAILABLE PAYERS =====")

                for record in self.db.select("Payer")[:10]:
                    print(f"ID: {record[0]} | Name: {record[1]} {record[2]}") # type: ignore

                payer = int(self.ask("\nID of the payer:", clear=False))

                print("\n===== AVAILABLE UNITS =====")

                for record in self.db.select("Unity")[:10]:
                    print(f"ID: {record[0]} | Location: {record[1]}") # type: ignore

                unity = int(self.ask("\nID of the unit:", clear=False))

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
                raise ValueError("Unexpected table name.")

            print("\nRecord inserted successfully!")

        except (ValueError, FileNotFoundError) as e:
            print(f"\nError: {e}")

        except Exception as e:
            print(f"\nError on inserting record: {e}")

    def delete_record(self, tableName: str):

        try:
            if tableName == "Payer":
                deleteRef = int(self.ask("ID of the payer: "))

            elif tableName == "Unity":
                deleteRef = int(self.ask("ID of the unit: "))

            elif tableName == "CondominiumPayment":
                deleteRef = int(self.ask("ID of the payment: "))

            else:
                raise ValueError("Unexpected table name.")

            self.db.delete(tableName, deleteRef)

            print("\nRecord removed successfully!")

        except ValueError as e:
            print(f"\nError: {e}")

        except Exception as e:
            print(f"\nError on removing record: {e}")

    def list_records(self, tableName: str):

        try:
            records = self.db.select(tableName)

            if not records:
                print("\nNo records found.")
                return

            print(f"\n===== {tableName.upper()} =====")

            for record in records:
                print(record)

        except Exception as e:
            print(f"\nError on listing records: {e}")

    def list_payments(self):

        try:
            payments = self.db.listPayments()

            if not payments:
                print("\nNo payments found.")
                return

            print("\n===== PAYMENTS =====")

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
                ID: {cpId}
                Unit: {unity}
                Payer: {payerName}
                Payment Date: {paymentDate}
                Receipt: {"Available" if comprovante else "Not available"}
                Reference Year: {yearRef}
                Reference Month: {monthRef}
                Registration Date: {registerDate}
                ------------------------------
                """)

        except Exception as e:
            print(f"\nError on listing payments: {e}")

    def download_receipt(self):

        try:
            cpId = int(self.ask("ID of the payment: "))

            output_path = self.ask(
                "Path to save the receipt "
                "(e.g., receipt.pdf): "
            ) or "comprovante.pdf"

            if self.db.downloadComprovante(cpId, output_path):
                print("\nReceipt downloaded successfully!")
                self.openAsUri(output_path)

            else:
                print("\nReceipt not found.")

        except ValueError as e:
            print(f"\nError: {e}")

        except Exception as e:
            print(f"\nError on downloading receipt: {e}")

    def manage_menu(self, tableName: str, menu: str):

        while True:
            self.clear_console()
            print(menu)

            option = input("Choose an option: ").strip()

            match option:
                case "1":
                    self.insert_record(tableName)
                    self.pause()

                case "2":
                    self.delete_record(tableName)
                    self.pause()

                case "3":
                    self.list_records(tableName)
                    self.pause()

                case "0":
                    break

                case _:
                    print("\nInvalid option.")
                    self.pause()

    def run(self):

        while True:
            self.clear_console()
            print(MENU)

            option = input("Choose an option: ").strip()

            match option:
                case "1":
                    self.manage_menu("Payer", PAYERS)

                case "2":
                    self.manage_menu("Unity", UNITS)

                case "3":
                    self.manage_menu("CondominiumPayment", PAYMENTS)

                case "4":
                    self.download_receipt()
                    self.pause()

                case "5":
                    self.list_payments()
                    self.pause()

                case "0":
                    print("\nClosing the system...")
                    break

                case _:
                    print("\nInvalid option.")
                    self.pause()
