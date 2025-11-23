# DESCRIPCIÓN DEL PROYECTO:
    
    El tema principal del proyecto es el registro de ususarios, donde se ha creado un API REST utilizando Flask y se realizarán las funciones CRUD utilizando POSTMAN. Los datos 
    que se registrarán por cada usuario son: 
        _ Nombres
        _ Apellidos
        _ Edad
        _ Email

# INSTRUCCIONES DE USO:

    1. Instalar dependencias:

    pip install flask mysql-connector-python

    2. Ejecutar el servidor:

    python app.py

    3. Probar con POSTMAN los métodos GET, POST, PUT y DELETE.
    
    4. A continuación, se explicará como usar los 4 métodos.

# MODO DE FUNCIONAMIENTO DE LOS 4 MÉTODOS IMPLEMENTADOS (EXPLICACIÓN):

    Todos los métodos que se presentan se deben realizar mediante POSTMAN.

    1. GET:
        
        Una vez que se ha seleccionado este método y se haya registrado más de un usuario: Para mostrar la lista de todos los usuarios registrados se debe colocar la siguiente URL:

            http://127.0.0.1:5000/users
        
        Finalmente, dar click en "Send"
    
    2. POST:

        Cuando se haya seleccionado este método: Para registrar un usuario, se debe colocar la siguiente URL: 

            http://127.0.0.1:5000/users
        
        Luego, dar click en "Body", una vez estando dentro de "Body", dar click en "raw" y ponerlo en modo "JSON".
        Una vez hecho este paso, se deben colocar los datos del usuario para el registro, como en el siguiente ejemplo:

            {
                "nombre": "Sir Arthur",
                "apellido": "Lozada Alayo",
                "edad": 20,
                "email": "sirarthur50@gmail.com"
            }

        Finalmente, dar click en "Send" (El usuario estará registrado)

        Nota: Si no se coloca ningun dato, saltará "error". Si los datos colocados en "nombre" y "apellido" no son textos o no colocó las comillas (""), saltará error. Si el dato colocado en "edad" no es un número entero mayor que cero, saltará error (no se coloca en comillas). Si el dato colocado en "email" no es un texto donde no se encuentra el símbolo "@" o no se colocó entre comillas, saltará error. 

    3. PUT:

        Cuando se haya seleccionado este método: Para actualizar algún dato de un usuario, se debe colocar este URL de la siguiente manera: 

            http://127.0.0.1:5000/users/<id>
        
        El <id> es el número identificador del usuario. Para saber cuál es, debe usar el método GET y ver su <id>.

        Luego, dar click en "Body". Una vez estando dentro de "Body", dar click en "raw" y ponerlo en modo "JSON".
        Una vez hecho este paso, se deben colocar los datos del usuario que se quieren actualizar, como en el siguiente ejemplo:

            Usuario inicial:

            {
                "nombre": "Brandon Michael",
                "apellido": "Mostacero Sanchez",
                "edad": 20,
                "email": "brandoncito69@gmail.com"
            }

            Actualizando el usuario: 
            (En este caso, se está actualizando la edad y el email)

            {
                "nombre": "Brandon Michael",
                "apellido": "Mostacero Sanchez",
                "edad": 25,
                "email": "brandon777@gmail.com"
            }

            (Tener en cuenta la nota explicada en el método POST)

            Finalmente, dar click en "Send" (El usuario estará actualizado)
    
    4. DELETE:

        Cuando se haya seleccionado este método: Para eliminar completamente un usuario, se debe colocar la siguiente URL:

            http://127.0.0.1:5000/users/<id>
        
        El <id> es el número identificador del usuario. Para saber cuál es, debe usar el método GET y ver su <id>.

        Finalmente, dar click en "Send".

# PRUEBAS DE FUNCIONAMIENTO USANDO POSTMAN:
    Funcionamiento de cada método (con parámetros correctos):

        1. POST:
            Registrando usuarios
![POST](images/post-correcto-1.png)
![POST](images/post-correcto-2.png)
![POST](images/post-correcto-3.png)
![POST](images/post-correcto-4.png)

        2. GET:
            Mostrando usuarios registrados
![GET](images/get-correcto.png)

        3. PUT:
            Actualizando "edad" y "correo" de 2 usuarios
![PUT](images/put-correcto-1.png)
![PUT](images/put-correcto-2.png)

    Mostrando actualización

![PUT](images/prueba-put.png)

        4. DELETE:
            Eliminando 2 usuarios
![DELETE](images/delete-correcto-1.png)
![DELETE](images/delete-correcto-2.png)

            Usuarios registrados ahora
![DELETE](images/prueba-delete.png)

    Errores por colocar parámetros incorrectos:

![PRUEBA](images/post-error-nombre.png)
![PRUEBA](images/post-error-apellido.png)
![PRUEBA](images/post-error-edad.png)
![PRUEBA](images/post-error-email.png)

    Sucederán los mismos errores si se coloca parámetros incorrectos en el método PUT.