create database agroconnect;
-- 1. Tablas Independientes (Catálogos)
CREATE TABLE rol(
    id SERIAL PRIMARY KEY , 
    nombre VARCHAR(100) NOT NULL
);

CREATE TABLE categoria(
    id SERIAL PRIMARY KEY ,
    nombre VARCHAR(255) NOT NULL
);

CREATE TABLE unidades_medida(
    id SERIAL PRIMARY KEY,
    nombre VARCHAR(55) NOT NULL,
    factor_conversion_kg FLOAT NOT NULL 
    -- Ejemplo: KG = 1, Arroba = 12.5, Bulto = 50, Libra = 0.5
);
-- 2. Usuarios (Base)
CREATE TABLE usuario(
    id SERIAL PRIMARY KEY ,
    correo VARCHAR(255) UNIQUE NOT NULL,
    telefono VARCHAR(15) UNIQUE NOT NULL,
    clave VARCHAR(255) NOT NULL,
    estado VARCHAR(50),
    rol_id INT,
    fecha_registro DATE,
    token_confirmacion VARCHAR(255),
    timestamp_confirmacion TIMESTAMP NULL,
    token_recuperar VARCHAR(255),
    timestamp_recuperar TIMESTAMP NULL,
    ultimo_login TIMESTAMP NULL,
    CONSTRAINT fk_usuario_rol FOREIGN KEY (rol_id) REFERENCES rol(id)
);

-- 3. Perfiles
CREATE TABLE agricultor (
    id SERIAL PRIMARY KEY ,
    usuario_id INT,
    nombre VARCHAR(255),
    municipio VARCHAR(255),
    vereda VARCHAR(255),
    direccion VARCHAR(255),
    coordenadas VARCHAR(255),
    hectareas FLOAT,
    cultivo_principal VARCHAR(255),
    acceso_internet BOOLEAN,
    nivel_digital INT,
    estado_verificacion VARCHAR(255),
    CONSTRAINT fk_agricultor_usuario FOREIGN KEY (usuario_id) REFERENCES usuario(id)
);

CREATE TABLE distribuidor (
    id SERIAL PRIMARY KEY ,
    usuario_id INT, 
    nombre VARCHAR(255),
    tipo VARCHAR(255),
    municipio VARCHAR(255),
    direccion VARCHAR(255),
    coordenadas VARCHAR(255),
    presupuesto_semanal DECIMAL(10,2),
    canal_compra_actual VARCHAR(255),
    CONSTRAINT fk_distribuidor_usuario FOREIGN KEY (usuario_id) REFERENCES usuario(id)
);

-- 4. Catálogo Global de Productos
CREATE TABLE producto (
    id SERIAL PRIMARY KEY ,
    categoria_id INT,
    nombre VARCHAR(255) NOT NULL,
    qr_codigo_base VARCHAR(255),
    imagen_url VARCHAR(500),
    CONSTRAINT fk_producto_categoria FOREIGN KEY (categoria_id) REFERENCES categoria(id)
);

-- 5. Gestión de Inventario y Variantes de Precio

CREATE TABLE inventario_agricultor (
    id SERIAL PRIMARY KEY ,
    agricultor_id INT,
    producto_id INT,
    stock_inicial_kg FLOAT NOT NULL,
    stock_actual_kg FLOAT NOT NULL, 
    fecha_cosecha DATE,
    estado VARCHAR(255),
    CONSTRAINT fk_inv_agricultor FOREIGN KEY (agricultor_id) REFERENCES agricultor(id),
    CONSTRAINT fk_inv_producto FOREIGN KEY (producto_id) REFERENCES producto(id)
);

CREATE TABLE variante_precio (
    id SERIAL PRIMARY KEY ,
    inventario_id INT,
    unidad_medida_id INT,
    precio DECIMAL(10,2) NOT NULL,
    CONSTRAINT fk_vp_inventario FOREIGN KEY (inventario_id) REFERENCES inventario_agricultor(id),
    CONSTRAINT fk_vp_medida FOREIGN KEY (unidad_medida_id) REFERENCES unidades_medida(id),
    CONSTRAINT uc_inventario_unidad UNIQUE (inventario_id, unidad_medida_id)
);

-- 6. Módulo de Inteligencia Artificial (Modelo -> Entrenamiento -> Emparejamiento Oferta-Demanda)

CREATE TABLE modelo_ia (
    id SERIAL PRIMARY KEY ,
    nombre VARCHAR(255) NOT NULL,
    arquitectura VARCHAR(255) NOT NULL,
    descripcion TEXT,
    fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    fecha_actualizacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE entrenamiento_ia (
    id SERIAL PRIMARY KEY ,
    modelo_id INT NOT NULL,
    dataset_usado VARCHAR(255) NOT NULL,
    hiperparametros JSON NOT NULL,
    metricas_resultado JSON,
    url_grafica_rendimiento VARCHAR(255),
    fecha_inicio TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    fecha_fin TIMESTAMP NULL,
    estado VARCHAR(50) NOT NULL,
    CONSTRAINT fk_entrenamiento_modelo FOREIGN KEY (modelo_id) REFERENCES modelo_ia(id)
);

-- 7. Pedidos, Pagos y Logística

CREATE TABLE pedido (
    id SERIAL PRIMARY KEY ,
    distribuidor_id INT,
    estado VARCHAR(255),
    precio_total DECIMAL(10,2),
    fecha_pedido TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_pedido_distribuidor FOREIGN KEY (distribuidor_id) REFERENCES distribuidor(id)
);

CREATE TABLE detalle_pedido(
    id SERIAL PRIMARY KEY ,
    pedido_id INT, 
    variante_precio_id INT,
    cantidad FLOAT,
    precio_unitario DECIMAL(10,2),
    CONSTRAINT fk_detalle_variante FOREIGN KEY (variante_precio_id) REFERENCES variante_precio(id),
    CONSTRAINT fk_detalle_pedido FOREIGN KEY (pedido_id) REFERENCES pedido(id)
);

CREATE TABLE calificacion(
    id SERIAL PRIMARY KEY ,
    puntaje INT,
    comentario VARCHAR(255),
    fecha_calificacion TIMESTAMP NULL,
    detalle_pedido_id INT UNIQUE NOT NULL,
    CONSTRAINT fk_detalle_pedido FOREIGN KEY (detalle_pedido_id) REFERENCES detalle_pedido(id)
);

CREATE TABLE oferta(
    id SERIAL PRIMARY KEY ,
    porcentaje_descuento FLOAT,
    fecha_inicio TIMESTAMP NULL,
    fecha_final TIMESTAMP NULL,
    variante_precio_id INT, 
    CONSTRAINT fk_variante_precio FOREIGN KEY (variante_precio_id) REFERENCES variante_precio(id)
);

CREATE TABLE pagos(
    id SERIAL PRIMARY KEY ,
    pedido_id INT,
    metodo VARCHAR(255),
    comprobante VARCHAR(255),
    fecha DATE,
    CONSTRAINT fk_pago_pedido FOREIGN KEY (pedido_id) REFERENCES pedido(id)
);

CREATE TABLE envios (
    id SERIAL PRIMARY KEY ,
    pedido_id INT,
    etapa VARCHAR(255),
    estado VARCHAR(100), 
    municipio_actual VARCHAR(255),
    coordenadas VARCHAR(255),
    transportista_id INT,
    fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_trazabilidad_pedido FOREIGN KEY (pedido_id) REFERENCES pedido(id)
);

CREATE TABLE detalle_envios(
    id SERIAL PRIMARY KEY , 
    envio_id INT,
    etapa VARCHAR(255), 
    fecha_inicio TIMESTAMP NULL,
    fecha_fin TIMESTAMP NULL,
    estado VARCHAR(100),
    coordenada_inicio VARCHAR(255), 
    coordenada_fin VARCHAR(255),
    CONSTRAINT fk_detalle_envios FOREIGN KEY (envio_id) REFERENCES envios(id)
);

CREATE TABLE cambio_auditoria(
    id SERIAL PRIMARY KEY , 
    tipo VARCHAR(255)
);

CREATE TABLE auditoria(
    id SERIAL PRIMARY KEY , 
    fecha_hora TIMESTAMP NULL, 
    detalle VARCHAR(300),
    cambio_id INT,
    usuario_id INT,
    CONSTRAINT fk_cambio_auditoria FOREIGN KEY (cambio_id) REFERENCES cambio_auditoria (id),
    CONSTRAINT fk_usuario FOREIGN KEY (usuario_id) REFERENCES usuario(id)
);


CREATE TABLE recomendacion_ia(
    id SERIAL PRIMARY KEY ,
    distribuidor_id INT,
    inventario_id INT,
    entrenamiento_id INT,
    puntaje_afinidad FLOAT,
    fecha_generacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_distribuidor FOREIGN KEY (distribuidor_id) REFERENCES distribuidor(id),
    CONSTRAINT fk_inventario_agricultor FOREIGN KEY (inventario_id) REFERENCES inventario_agricultor(id),
    CONSTRAINT fk_recomendacion_entrenamiento FOREIGN KEY (entrenamiento_id) REFERENCES entrenamiento_ia(id)
);