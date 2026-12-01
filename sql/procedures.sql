USE `db-m3`;

DELIMITER $$

CREATE PROCEDURE IF NOT EXISTS insertPayer(
    IN ip_firstName VARCHAR(50),
    IN ip_lastName VARCHAR(50),
    IN ip_email VARCHAR(100),
    IN ip_phone VARCHAR(50)
)
BEGIN 
    INSERT INTO Payer(firstName, lastName, email, phone)
    VALUES (ip_firstName, ip_lastName, ip_email, ip_phone);
END $$

CREATE PROCEDURE IF NOT EXISTS insertUnity(IN iu_location VARCHAR(100))
BEGIN
    INSERT INTO Unity(location) VALUES (iu_location);
END $$

CREATE PROCEDURE IF NOT EXISTS insertCondominiumPayment(
    IN icp_paymentDate DATE,
    IN icp_comprovante BLOB,
    IN icp_yearRef INTEGER,
    IN icp_monthRef INTEGER,
    IN icp_payer INTEGER,
    IN icp_unity INTEGER
)
BEGIN
    INSERT INTO CondominiumPayment(paymentDate, comprovante, yearRef, monthRef, payer, unity)
    VALUES (icp_paymentDate, icp_comprovante, icp_yearRef, icp_monthRef, icp_payer, icp_unity);
END $$

CREATE PROCEDURE IF NOT EXISTS deletePayer(IN dp_numIdentificator INTEGER)
BEGIN
    DELETE FROM Payer
    WHERE numIdentificator = dp_numIdentificator;
END $$

CREATE PROCEDURE IF NOT EXISTS deleteUnity(IN du_numIdentificator INTEGER)
BEGIN
    DELETE FROM Unity
    WHERE numIdentificator = du_numIdentificator;
END $$

CREATE PROCEDURE IF NOT EXISTS deleteCondominiumPayment(IN dcp_cpId INTEGER)
BEGIN   
    DELETE FROM CondominiumPayment
    WHERE cpId = dcp_cpId;
END $$
DELIMITER ;

