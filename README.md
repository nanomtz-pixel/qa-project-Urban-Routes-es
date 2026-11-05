Proyecto Urban Routes: Automatización de pruebas web
1. Descripción del proyecto

Este proyecto consiste en automatizar pruebas de la aplicación web Urban Routes para verificar el correcto funcionamiento del proceso de solicitud de un taxi.

Mediante Selenium WebDriver y pytest, se comprueba que la aplicación permita configurar un viaje, seleccionar servicios adicionales, introducir los datos necesarios y completar el proceso de solicitud hasta visualizar la información del conductor.

2. Archivos del proyecto

A continuación, se describen los archivos y carpetas principales del proyecto y su función:

Archivo o carpeta	Descripción
main.py	Contiene los casos de prueba y la automatización del flujo de solicitud de taxi.
data.py	Contiene los datos utilizados durante las pruebas.
.venv/	Contiene el entorno virtual de Python y las dependencias del proyecto.
README.md	Contiene la descripción del proyecto y las instrucciones para ejecutar las pruebas.
3. Requisitos

Antes de ejecutar las pruebas, asegúrate de contar con los siguientes elementos:

Python instalado.
Las librerías selenium y pytest.
Google Chrome instalado.
Acceso a la aplicación web de Urban Routes.
PyCharm o cualquier otro entorno de desarrollo compatible con Python.
3.1. Datos de prueba

El proyecto utiliza datos simulados proporcionados por el entorno de pruebas de Urban Routes para realizar las diferentes validaciones.

El número telefónico, el código SMS y los datos de la tarjeta bancaria utilizados durante la automatización corresponden a datos de prueba, por lo que no se utilizan números telefónicos ni información bancaria personal o real.

Estos datos permiten completar el flujo de solicitud de taxi y verificar el comportamiento de la aplicación de forma controlada.

3.2. Instalación de las librerías

Si las dependencias todavía no están instaladas, ejecuta el siguiente comando en la terminal:

bash
python -m pip install selenium pytest

4. Escenarios automatizados

La automatización contempla las siguientes acciones durante el proceso de solicitud de un taxi:

Configurar las direcciones de origen y destino.
Seleccionar la tarifa Comfort.
Introducir el número de teléfono y completar su validación mediante código SMS.
Agregar una tarjeta bancaria.
Escribir un mensaje para el conductor.
Activar las opciones de manta y pañuelos.
Seleccionar dos unidades de helado.
Solicitar un taxi y verificar la aparición del modal de búsqueda.
Esperar y verificar la información del conductor.
5. Cómo ejecutar las pruebas

Sigue estos pasos para ejecutar las pruebas automatizadas:

Abre el proyecto en PyCharm.
Abre la terminal del proyecto.
Comprueba que el entorno virtual esté disponible.
Ejecuta el siguiente comando:
powershell
.venv\Scripts\python.exe -m pytest -s -v main.py


Este comando ejecuta las pruebas definidas en main.py y muestra los resultados detallados gracias a las opciones -s y -v.

-s: permite visualizar los mensajes impresos durante la ejecución.
-v: muestra información detallada de cada prueba.
6. Resultados esperados

Las pruebas automatizadas permiten verificar el funcionamiento del flujo de solicitud de taxi en Urban Routes.

Entre las principales validaciones se encuentran:

Configuración del viaje

Verifica que se puedan introducir las direcciones de origen y destino y seleccionar correctamente la tarifa Comfort.

Datos y servicios adicionales

Comprueba la introducción y valid