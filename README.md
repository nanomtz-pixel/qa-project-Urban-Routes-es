\# Proyecto Urban Routes: Automatización de pruebas web



Automatización de pruebas web para validar el proceso de solicitud de un taxi en Urban Routes mediante \*\*Python\*\*, \*\*Selenium WebDriver\*\* y \*\*pytest\*\*.



\---



\## 1. Descripción del proyecto



Este proyecto consiste en automatizar pruebas de la aplicación web \*\*Urban Routes\*\* para verificar el correcto funcionamiento del proceso de solicitud de un taxi.



Mediante Selenium WebDriver y pytest, se comprueba que la aplicación permita configurar un viaje, seleccionar servicios adicionales, introducir los datos necesarios y completar el proceso de solicitud hasta visualizar la información del conductor.



\## 2. Archivos del proyecto



A continuación, se describen los archivos y carpetas principales del proyecto y su función:



| Archivo o carpeta | Descripción |

|:------------------|:------------|

| `main.py` | Contiene los casos de prueba y la automatización del flujo de solicitud de taxi. |

| `data.py` | Contiene los datos utilizados durante las pruebas. |

| `.venv/` | Contiene el entorno virtual de Python y las dependencias del proyecto. |

| `README.md` | Contiene la descripción del proyecto y las instrucciones para ejecutar las pruebas. |



\## 3. Requisitos



Antes de ejecutar las pruebas, asegúrate de contar con los siguientes elementos:



\- Python instalado.

\- Las librerías `selenium` y `pytest`.

\- Google Chrome instalado.

\- Acceso a la aplicación web de Urban Routes.

\- PyCharm o cualquier otro entorno de desarrollo compatible con Python.



\### Datos de prueba



El proyecto utiliza datos simulados proporcionados por el entorno de pruebas de Urban Routes para realizar las diferentes validaciones.



El número telefónico, el código SMS y los datos de la tarjeta bancaria utilizados durante la automatización corresponden a datos de prueba, por lo que no se utilizan números telefónicos ni información bancaria personal o real.



> \*\*Nota:\*\* Los datos simulados permiten completar el flujo de solicitud de taxi y verificar el comportamiento de la aplicación de forma controlada.



\### Instalación de las librerías



Si las dependencias todavía no están instaladas, ejecuta el siguiente comando en la terminal:



```bash

python -m pip install selenium pytest

