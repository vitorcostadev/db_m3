USE `db-m3`;

DELIMITER $
CREATE TRIGGER beforeCondominiumPayment BEFORE INSERT
ON CondominiumPayment
FOR EACH ROW
BEGIN
    SET NEW.registerDate = now();
END$

DELIMITER ;

SHOW TRIGGERS;