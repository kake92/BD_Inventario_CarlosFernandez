CREATE DATABASE IF NOT EXISTS inventario_python;
USE inventario_python;

CREATE TABLE categorias (
    id_categoria INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL UNIQUE
);

CREATE TABLE productos (
    id_producto INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(150) NOT NULL,
    precio DECIMAL(12,2) NOT NULL,
    stock INT NOT NULL,
    id_categoria INT NOT NULL,
    FOREIGN KEY (id_categoria)
        REFERENCES categorias(id_categoria),
    CHECK (precio >= 0),
    CHECK (stock >= 0)
);

INSERT INTO categorias (nombre) VALUES
('Informatica'),
('Accesorios'),
('Electronica');

INSERT INTO productos
(nombre, precio, stock, id_categoria)
VALUES
('Mouse inalambrico', 85000, 20, 2),
('Teclado USB', 120000, 15, 2),
('Monitor LED', 950000, 8, 1),
('Pendrive 64 GB', 65000, 30, 2),
('Parlante Bluetooth', 180000, 12, 3);

USE inventario_python;

SELECT
    p.id_producto,
    p.nombre,
    p.precio,
    p.stock,
    c.nombre AS categoria
FROM productos p
INNER JOIN categorias c
    ON p.id_categoria = c.id_categoria;