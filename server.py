from connector import MySqlConnection

def main() -> None:
    connection = MySqlConnection(
        host="localhost",
        password="op2123",
        db="db-m3"
    )
    
    connection.insert("Paye", firstName="Vitor", lastName="Kawa", email="vitor@ggggg.com", phone="48999992")
    print(connection.select("Payer"))
    
if __name__ == '__main__': main()