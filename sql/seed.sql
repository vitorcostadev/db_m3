
USE `db-m3`;

DROP PROCEDURE IF EXISTS seedDatabase;

DELIMITER $$

CREATE PROCEDURE seedDatabase()
BEGIN
    DECLARE i INT DEFAULT 1;
    DECLARE v_payer INT;
    DECLARE v_unity INT;
    DECLARE v_payment_date DATE;

    DECLARE v_first_name VARCHAR(50);
    DECLARE v_last_name VARCHAR(50);
    DECLARE v_location VARCHAR(100);

    WHILE i <= 100 DO

        SET v_first_name = ELT(i,
            'Ana', 'Bruno', 'Carolina', 'Daniel', 'Eduarda',
            'Felipe', 'Gabriela', 'Henrique', 'Isabela', 'Joao',
            'Larissa', 'Marcos', 'Natalia', 'Otavio', 'Patricia',
            'Rafael', 'Sabrina', 'Thiago', 'Vanessa', 'William',
            'Amanda', 'Bernardo', 'Camila', 'Diego', 'Elisa',
            'Fernando', 'Giovana', 'Heitor', 'Julia', 'Leonardo',
            'Mariana', 'Nicolas', 'Olivia', 'Pedro', 'Quezia',
            'Renata', 'Samuel', 'Tatiana', 'Vinicius', 'Yasmin',
            'Adriana', 'Breno', 'Clara', 'Davi', 'Esther',
            'Fabio', 'Gustavo', 'Helena', 'Igor', 'Luana',
            'Arthur', 'Bianca', 'Caio', 'Debora', 'Enzo',
            'Flavia', 'Gabriel', 'Heloisa', 'Isaque', 'Leticia',
            'Alexandre', 'Beatriz', 'Cesar', 'Daniele', 'Eduardo',
            'Francisco', 'Guilherme', 'Irene', 'Jorge', 'Livia',
            'Anderson', 'Bruna', 'Cecilia', 'Douglas', 'Emanuel',
            'Fernanda', 'Giuliano', 'Hugo', 'Ingrid', 'Lucas',
            'Alessandra', 'Breno', 'Cristina', 'Diana', 'Evandro',
            'Fabiana', 'Geraldo', 'Hilda', 'Ivan', 'Lorena',
            'Antonio', 'Bárbara', 'Claudio', 'Denise', 'Erick',
            'Flavio', 'Gisele', 'Ismael', 'Jonas', 'Mirela'
        );

        SET v_last_name = ELT(i,
            'Silva', 'Santos', 'Oliveira', 'Souza', 'Pereira',
            'Costa', 'Rodrigues', 'Almeida', 'Nascimento', 'Lima',
            'Araujo', 'Fernandes', 'Carvalho', 'Gomes', 'Martins',
            'Rocha', 'Ribeiro', 'Alves', 'Monteiro', 'Mendes',
            'Barros', 'Freitas', 'Barbosa', 'Pinto', 'Moura',
            'Cavalcanti', 'Dias', 'Castro', 'Cardoso', 'Correia',
            'Teixeira', 'Moreira', 'Vieira', 'Nunes', 'Campos',
            'Andrade', 'Miranda', 'Batista', 'Melo', 'Cunha',
            'Machado', 'Ramos', 'Azevedo', 'Tavares', 'Rezende',
            'Farias', 'Duarte', 'Peixoto', 'Moraes', 'Macedo',
            'Borges', 'Siqueira', 'Pacheco', 'Coelho', 'Goncalves',
            'Figueiredo', 'Neves', 'Medeiros', 'Assis', 'Viana',
            'Lopes', 'Garcia', 'Cruz', 'Moreira', 'Santana',
            'Fonseca', 'Brito', 'Leal', 'Abreu', 'Vasconcelos',
            'Sales', 'Dantas', 'Queiroz', 'Amaral', 'Prado',
            'Lacerda', 'Bastos', 'Matos', 'Rangel', 'Furtado',
            'Serra', 'Mota', 'Paiva', 'Coutinho', 'Braga',
            'Macedo', 'Resende', 'Aguiar', 'Porto', 'Sampaio',
            'Menezes', 'Xavier', 'Guimaraes', 'Bittencourt',
            'Magalhaes', 'Pimentel', 'Cordeiro', 'Brandao',
            'Vilela', 'Lins'
        );

        CALL insertPayer(
            v_first_name,
            v_last_name,
            CONCAT('cliente', LPAD(i, 3, '0'), '@exemplo.com'),
            CONCAT('489', LPAD(1000000 + i, 7, '0'))
        );

        SELECT numIdentificator
        INTO v_payer
        FROM Payer
        WHERE email = CONCAT('cliente', LPAD(i, 3, '0'), '@exemplo.com');

        SET v_location = CONCAT(
            'Bloco ',
            CHAR(64 + FLOOR((i - 1) / 10) + 1),
            ', Apartamento ',
            LPAD(i, 3, '0')
        );

        CALL insertUnity(v_location);

        SELECT numIdentificator
        INTO v_unity
        FROM Unity
        WHERE location = v_location;

        SET v_payment_date = DATE_ADD(
            '2018-01-01',
            INTERVAL (i - 1) MONTH
        );

        CALL insertCondominiumPayment(
            v_payment_date,
            NULL,
            YEAR(v_payment_date),
            MONTH(v_payment_date),
            v_payer,
            v_unity
        );

        SET i = i + 1;

    END WHILE;

END $$

DELIMITER ;

CALL seedDatabase();

DROP PROCEDURE seedDatabase;
