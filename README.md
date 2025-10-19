# Psicosfa 
Psicoscfa es un proyecto hecho en python para administrar citas de psicologia
para abrir el proyecto es necesario agregar el siguiente archivo en la carpeta principal con el siguiente contenido

tokyo-kingdom-421518-baf2f230c60e.json

y debes agregar las claves para acceder a google calendar con google cloud

para poder correr el proyecto debes crear el entorno virtual esto de hace con el siguiente comando:

```bash
py -m venv venv
```

ahora debes activar el entorno virtual e instalar las librerias si es la primera vez que usas el codigo en este computador:

```bash
.\venv\scripts\activate  // en powersheññ

source venv/Scripts/activate  // en git bash

pip install -r requirements.txt 
```

La base de datos esta en sqlite en el archivo psicosfabase.bd


para correr el proyecto debe utilizar el comando runserver


```bash
py manage.py runserver
```
