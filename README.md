#Subir una carpeta o carpetas a GitHub

Ir a GitHub, e iniciar sesion

https://github.com/

Ahora vamos a Visual Studio Code, en la parte inferior izquierda, donde se ve como un logo de perfil, verificar si una persona dejo la sesion abierta. 

==SI ESTÁ ABIERTA UNA CUENTA==

Le damos click en la cuenta de la persona y presionamos Sing Out.

==INVOCAR TERMINAL==

Introducir el nombre de usuario de GitHub, en la parte superior derecha de GitHub, darle en profile, el que está en la parte superior izquierda

En la parte superior de VSC, Terminal > New Terminal.

Introducir los siguientes comandos en la Terminal.

Introducir Nombre de usuario de GitHub
git config --global user.name NombreUsuario

Introducir el correo con el que se registro en GitHub
git config --global user.email correoUsuario

VSC como editor de Git
git config --global core.editor "code --wait"

#Para subir a GitHub

Parte lateral izquierda, generalmente click debajo de la lupa, en la opcion source control o CTRL+SHIFT+G.

Le damos al botón Inicializar Repositorio. Sino aparece esa opcion bortrar el archivo oculto .git de la o las carpetas contenedoras.

Colocar Mensaje Obligatorio de que fue lo que se hizo y clicamos en commit