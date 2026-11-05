# Proyecto Urban Routes: Automatización de pruebas web

---

## 1. Descripción del proyecto

Este proyecto consiste en automatizar pruebas de la aplicación web **Urban Routes**, utilizando Selenium WebDriver y Pytest.

El objetivo es verificar el flujo de solicitud de un taxi, desde la configuración de las direcciones hasta la confirmación de la búsqueda y la detección de la información del conductor.

Se comprueba el funcionamiento de las principales interacciones de la aplicación mediante pruebas automatizadas.

## 2. Archivos del proyecto

A continuación, se describen los archivos principales del proyecto y su función:

| **Archivo** | **Descripción** |
|---|---|
| `main.py` | Contiene los localizadores, métodos de automatización y casos de prueba. |
| `data.py` | Contiene los datos utilizados durante las pruebas. |
| `README.md` | Contiene la descripción del proyecto y las instrucciones para ejecutar las pruebas. |
| `.gitignore` | Especifica los archivos y carpetas que Git debe ignorar. |

## 3. Requisitos

Antes de ejecutar las pruebas, asegúrate de contar con los siguientes elementos:

- Python instalado.
- Google Chrome.
- Las librerías `selenium` y `pytest`.
- Acceso a la aplicación de pruebas Urban Routes.
- PyCharm o una terminal compatible.

### 3.1. Instalación de las librerías

Ejecuta el siguiente comando en la terminal para instalar las dependencias necesarias:

```bash
python -m pip install selenium pytest
```

## 4. Cómo ejecutar las pruebas

Sigue estos pasos para ejecutar las pruebas automatizadas:

1. Abre el proyecto en PyCharm.
2. Abre la terminal del proyecto.
3. Comprueba que el entorno virtual esté activado.
4. Ejecuta el siguiente comando:

```powershell
.venv\Scripts\python.exe -m pytest -s -v main.py
```

Este comando ejecuta las pruebas definidas en `main.py`.

Las opciones utilizadas son:

- `-s`: permite visualizar los mensajes impresos durante la ejecución.
- `-v`: muestra los resultados de las pruebas en modo detallado.

## 5. Escenarios automatizados

La automatización contempla las siguientes acciones:

1. Configuración de las direcciones de origen y destino.
2. Selección de la tarifa Comfort.
3. Introducción y confirmación del número de teléfono mediante código SMS.
4. Agregado de una tarjeta bancaria.
5. Introducción de un mensaje para el conductor.
6. Activación de la opción de manta y pañuelos.
7. Selección de dos unidades de helado.
8. Solicitud del taxi.
9. Verificación del modal de búsqueda del automóvil.
10. Espera y detección de la información del conductor.

## 6. Resultados de las pruebas

En la última ejecución validada se obtuvieron los siguientes resultados:

```text
collected 2 items

main.py::TestUrbanRoutes::test_set_route PASSED
main.py::TestUrbanRoutes::test_select_comfort PASSED

2 passed
```

También se verificó que Selenium detectara el cambio del modal de búsqueda de automóvil a la información del conductor.

### 6.1. Solución de problemas

Si alguna prueba falla, revisa los siguientes elementos:

- Los localizadores utilizados para identificar los elementos de la página.
- Los tiempos de espera y las condiciones de sincronización.
- Los datos definidos en `data.py`.
- Los mensajes de error generados por Selenium o Pytest.
- El estado de la aplicación durante la ejecución.

Esta revisión permitirá identificar posibles errores en la automatización, los datos de prueba o la interacción con la aplicación.

---

## 7. Repositorio

El código fuente del proyecto se encuentra disponible en GitHub:

https://github.com/nanomtz-pixel/qa-project-Urban-Routes-es

## 8. Resumen

El proyecto permite comprobar mediante pruebas automatizadas el flujo de solicitud de un taxi en Urban Routes.

La implementación de Selenium WebDriver y Pytest facilita la validación de las interacciones principales de la aplicación y la detección de posibles errores durante el proceso de reserva.