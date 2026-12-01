CREATE IF NOT EXISTS DATABASE `db-m3`;

USE `db-m3`;

CREATE TABLE IF NOT EXISTS Unity(
    numIdentificator INTEGER AUTO_INCREMENT PRIMARY KEY,
    location VARCHAR(100) NOT NULL    
);

CREATE TABLE IF NOT EXISTS Payer(
    numIdentificator INTEGER AUTO_INCREMENT PRIMARY KEY,
    firstName VARCHAR(50) NOT NULL,
    lastName VARCHAR (50) NOT NULL,
    email VARCHAR(100),
    phone VARCHAR(50)
);

CREATE TABLE IF NOT EXISTS CondominiumPayment(
    cpId INTEGER AUTO_INCREMENT PRIMARY KEY,
    paymentDate DATE NOT NULL,
    comprovante BLOB,
    yearRef INTEGER NOT NULL,
    monthRef INTEGER NOT NULL,
    registerDate DATE NOT NULL,

    payer INTEGER,
    unity INTEGER,

    FOREIGN KEY (payer) REFERENCES Payer(numIdentificator),
    FOREIGN KEY (unity) REFERENCES Unity(numIdentificator)
);