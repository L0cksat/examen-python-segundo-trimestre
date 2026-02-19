# Parte practica - Prueba Segundo Trimestre Python

Stephen Nicholas Jones De Giorgi

Este repo es para la prueba del segundo Trimestre para la parte practica de Python.

## Descripción del proyecto
 Este proyecto consiste en el desarrollo de una API RESTful utilizando el framwork de FAST Api. Su objetivo principal es gestionar un sistema de incidencias de soporte técnico, interactuando con una base de datos MySQL en este caso la base de datos fastapi_incidentes a través del ORM SLQAlchemy.
La API expone varios Endpoints para la gestión de datos:
-	Un Endpoint público GET /incidencias que obtiene y devuelve el listado de incidencias almacenadas de forma real en la base de datos

-	Un sistema de seguridad y autenticación mediante token JWT, validando credenciales contra un usuario (sin persistencia de base de datos) a través del Endpoint POST /login.

-	Enpoints protegidos, como POST /incidencias, que exige la cabecera de autorización con un token válido para poder insertar nuevos registros en la base de datos.

Finalmente, toda la aplicación cuenta documentación automática e interactiva generada por Swagger, accesible desde la ruta /docs, lo que permite probar fácilmente tanto los Endpoints públicos como los protegidos.
Aquí tienes el seguimiento del Swagger
