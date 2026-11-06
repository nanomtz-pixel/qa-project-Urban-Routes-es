# Proyecto Urban Routes: Automatización de pruebas web

---

## 1. Descripción del proyecto

Este proyecto consiste en automatizar pruebas de la aplicación web **Urban Routes**, utilizando Selenium WebDriver y Pytest.

El objetivo es verificar el flujo de solicitud de un taxi, desde la configuración de las direcciones hasta la aparición del modal de búsqueda del automóvil.

Se comprueba el funcionamiento de las principales interacciones de la aplicación mediante nueve pruebas automatizadas e independientes.

## 2. Archivos del proyecto

A continuación, se describen los archivos principales y su función:

| Archivo | Descripción |
|---|---|
| `main.py` | Contiene los nueve casos de prueba, las fixtures y las validaciones mediante aserciones. |
| `pages.py` | Contiene los localizadores y métodos para interactuar con los elementos de la aplicación, siguiendo el patrón Page Object Model (POM). |
| `helpers.py` | Contiene la función `retrieve_phone_code()`, utilizada para recuperar el código SMS desde los registros de rendimiento de Chrome. |
| `data.py` | Contiene los datos utilizados durante las pruebas, como las direcciones, el número telefónico y los datos de la tarjeta. |
| `README.md` | Contiene la descripción del proyecto y las instrucciones para ejecutar las pruebas. |
| `.gitignore` | Especifica los archivos y carpetas que Git debe ignorar. |

## 3. Tecnologías y herramientas utilizadas

- **Python:** lenguaje de programación utilizado para desarrollar las pruebas.
- **Selenium WebDriver:** herramienta para automatizar las interacciones con la aplicación web.
- **Pytest:** framework utilizado para organizar y ejecutar las pruebas automatizadas.
- **Page Object Model (POM):** patrón de diseño utilizado para separar los localizadores y las acciones de la página de los casos de prueba.
- **Chrome:** navegador utilizado para ejecutar las pruebas.
- **Git y GitHub:** herramientas para el control de versiones y el almacenamiento del código fuente.

### 3.1. Requisitos

Antes de ejecutar las pruebas, asegúrate de contar con los siguientes elementos:

- Python instalado.
- Google Chrome.
- Las librerías `selenium` y `pytest`.
- Acceso a la aplicación de pruebas Urban Routes.
- PyCharm o una terminal compatible.

### 3.2. Instalación de las librerías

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

El proyecto contiene nueve pruebas independientes que verifican las siguientes funcionalidades:

1. **Configuración de la ruta:** comprobar que se establezcan correctamente las direcciones de origen y destino.
2. **Selección de tarifa Comfort:** verificar que la tarifa Comfort quede seleccionada.
3. **Registro del número telefónico:** comprobar que el número telefónico se introduzca correctamente.
4. **Agregado de tarjeta bancaria:** verificar que la tarjeta se registre como método de pago.
5. **Código de seguridad:** comprobar que el CVV se introduzca correctamente en el formulario de la tarjeta.
6. **Mensaje para el conductor:** verificar que el mensaje se introduzca correctamente.
7. **Solicitud de manta y pañuelos:** comprobar que la opción correspondiente quede seleccionada.
8. **Pedido de dos helados:** verificar que el contador muestre dos unidades.
9. **Modal de búsqueda del taxi:** comprobar que aparezca el modal de búsqueda del automóvil después de completar el flujo de solicitud.

## 6. Resultados de las pruebas

En la última ejecución realizada en PyCharm, los nueve casos de prueba finalizaron correctamente.

```text
collected 9 items

main.py::test_configure_starting_route PASSED
main.py::test_select_comfort_tariff PASSED
main.py::test_register_phone_number PASSED
main.py::test_add_bank_card PASSED
main.py::test_confirm_security_code PASSED
main.py::test_send_message_to_driver PASSED
main.py::test_request_blanket_and_tissues PASSED
main.py::test_order_two_ice_creams PASSED
main.py::test_taxi_search_modal_appears PASSED

======================== 9 passed in 84.77s ========================
```

**Resultado:** 9 pruebas aprobadas, sin fallos en esa ejecución.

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

La implementación de Selenium WebDriver, Pytest y el patrón Page Object Model facilita la organización, ejecución y mantenimiento de las pruebas, así como la validación de las principales interacciones de la aplicación.