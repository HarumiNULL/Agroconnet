# Agroconnect
## Configuración del entorno (Backend)
1. Clonar el repositorio (git clone __link del repositorio_)
2. Crear el entorno virtual de la raiz (python -m venv .venv)
3. Activar el entorno virtual (en Windows PowerShell: .venv\Scripts\Activate.ps1).
4. Instalar las dependencias (pip install -r backend/requirements.txt).

## DATABASE
Dentro de la carpeta database esta el scrip de la estructura base de la base de datos para que lo puedas replicar mientras se sube a la nube la base de datos final.  

## ARQUITECTURA 
backend/
├── requirements.txt        # Lista de librerías de Python
├── .env                    # Contraseña de PostgreSQL y claves secretas (NO se sube a Git)
└── app/
    ├── main.py             # Punto de entrada donde arranca FastAPI
    ├── database.py         # Conexión con PostgreSQL (engine y sesión)
    ├── models/             # Clases SQLAlchemy (espejo de tus 17 tablas)
    ├── schemas/            # Modelos Pydantic (validan qué datos entran y salen de la API)
    └── routers/            # Endpoints separados por tema (usuarios, productos, pedidos, ia)

## CONCEPTOS CLAVE 
### ORM(SQLAlchemy)
En lugar de escribir consultas SQL crudas (SELECT * FROM ...) regadas por todo tu código Python, usarás un ORM (Object-Relational Mapping), específicamente SQLAlchemy. Un ORM actúa como un traductor: te permite representar cada tabla de PostgreSQL como una clase de Python y cada fila como un objeto, evitando errores de sintaxis SQL y protegiéndote contra inyección SQL.

