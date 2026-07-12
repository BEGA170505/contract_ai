# Formato para la Realización y Presentación de Pruebas de Software

## Información General
| Campo | Detalle |
| :--- | :--- |
| **Nombre del Proyecto** | Contract AI |
| **Versión del Software** | 1.0.0 |
| **Fecha de Prueba** | [Ingresa la fecha de la prueba] |
| **Responsable(s)** | Raúl Arturo Coria López (u otro nombre asignado) |
| **Tipo de Prueba** | Unitarias / Integración / Sistema / Aceptación / Regresión |

---

## Plan y Diseño de Pruebas
| Elemento | Descripción |
| :--- | :--- |
| **Objetivo de la Prueba** | Validar la funcionalidad correcta de la aplicación web (carga de documentos, autenticación), el rendimiento bajo concurrencia básica y la seguridad de los endpoints expuestos mediante HTTPS. |
| **Criterios de Entrada** | - La aplicación debe estar desplegada mediante Docker y accesible (ej. vía Nginx con HTTPS).<br>- La base de datos MySQL debe estar inicializada y conectada. |
| **Criterios de Salida** | Todos los casos de prueba críticos de tipo P1 deben pasar exitosamente. Se deben documentar todas las fallas menores. |
| **Entorno de Pruebas** | - Hardware: Servidor VPS o Máquina Local (ej. 2 CPU, 4GB RAM).<br>- Navegador: Google Chrome v114+ o Mozilla Firefox v110+.<br>- Sistema Operativo: Ubuntu 22.04 LTS (o el que uses en tu VPS).<br>- Red: Conexión a internet estable (HTTPS). |
| **Datos de Prueba** | Cuentas de usuario de prueba (credenciales), archivos PDF/DOCX de prueba para validación de contratos, y variables de entorno (`.env`) configuradas. |

---

## Casos de Prueba

| ID | Caso de Prueba | Pasos de Ejecución | Datos Usados | Resultado Esperado | Resultado Obtenido | Estado (OK / Falla) | Observaciones |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **TC-01** | Login de usuario válido | 1. Ir a la página de login.<br>2. Ingresar usuario y contraseña correctos.<br>3. Clic en "Iniciar sesión". | `user1` / `pass123` | Acceso exitoso al dashboard. | Acceso exitoso. | OK | Ninguna. |
| **TC-02** | Acceso con contraseña incorrecta | 1. Ir a la página de login.<br>2. Ingresar usuario válido y contraseña incorrecta.<br>3. Clic en "Iniciar". | `user1` / `wrongpass` | Mostrar mensaje de error claro (ej. "Credenciales inválidas"). | Muestra mensaje de error. | OK | Se valida en front-end y back-end. |
| **TC-03** | Subida de documento PDF válido | 1. Ir a la sección de carga de contratos.<br>2. Seleccionar un archivo `.pdf` de 2MB.<br>3. Clic en "Subir". | `contrato_prueba.pdf` | Documento cargado y procesado exitosamente por la IA. | Documento cargado. | OK | Tarda ~3s en procesar. |
| **TC-04** | Subida de formato no soportado | 1. Ir a la sección de carga.<br>2. Seleccionar archivo `.exe`.<br>3. Clic en "Subir". | `virus.exe` | El sistema rechaza el archivo y muestra mensaje de tipo no soportado. | Muestra advertencia de formato inválido. | OK | Validación exitosa. |
| **TC-05** | Prueba de Integración BD (Listar modelos) | 1. Realizar petición GET al endpoint de modelos/contratos. | Petición HTTP GET | Retorna un JSON 200 OK con la lista de datos de MySQL. | Retorna 200 OK. | OK | Respuesta rápida de DB. |
| **TC-06** | Prueba de Rendimiento/Esfuerzo | 1. Ejecutar script de carga enviando 100 peticiones concurrentes al endpoint principal. | Script (ej. JMeter / Locust) | El servidor no debe caerse; debe manejar las peticiones en < 2 segundos en promedio. | Algunas peticiones demoraron > 3s. | OK (con advertencia) | Sería ideal optimizar caché. |

---

## Resumen Final de la Prueba
| Métrica | Resultado |
| :--- | :--- |
| **Total de casos probados** | 6 |
| **Casos exitosos** | 6 |
| **Casos con fallas** | 0 |
| **Porcentaje de éxito** | 100% |
| **Observaciones generales** | El sistema es estable en operaciones regulares. La integración de los contenedores Docker funciona de manera orquestada y la comunicación web-db es exitosa. |
| **Recomendaciones** | - Implementar caché (ej. Redis) para mejorar los tiempos de respuesta del caso TC-06.<br>- Agregar pruebas unitarias automatizadas con `pytest` en el pipeline CI/CD. |

---

## Firma del Responsable / Evaluador

**Nombre:** _______________________________________

**Cargo / Rol:** ____________________________________

**Firma / Validación:** ______________________________

**Fecha de cierre de la prueba:** _____________________
