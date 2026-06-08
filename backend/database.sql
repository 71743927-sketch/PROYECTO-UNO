CREATE DATABASE EjercicioUnoDB;
GO

USE EjercicioUnoDB;
GO

CREATE TABLE Persona (
    docIdentidad VARCHAR(20) NOT NULL PRIMARY KEY,
    nombre VARCHAR(120) NOT NULL,
    edad INT NOT NULL,
    correo VARCHAR(150) NOT NULL
);
GO

INSERT INTO Persona (docIdentidad, nombre, edad, correo)
VALUES
('12345678', 'Juan Perez', 25, 'juan@example.com'),
('87654321', 'Maria Lopez', 30, 'maria@example.com');
GO
