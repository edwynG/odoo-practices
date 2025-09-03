# Practicas de Odoo - Módulos Odoo
Este repositorio está destinado a la creación y experimentación con nuevos módulos en Odoo. Su propósito es servir como espacio de práctica para desarrollar, personalizar y probar funcionalidades que puedan ser útiles en la gestión del negocio.

>[!NOTE]
> Los **obejetivo principales** de este repositorio son:
> - Personalizar módulos estándar de Odoo para cubrir los procesos internos del sector inmobiliario.
> - Desarrollar nuevas funcionalidades que optimicen la gestión de propiedades, clientes, contratos y operaciones del negocio.
> - Contar con una documentación clara y detallada sobre cada funcionalidad adaptada a las necesidades del negocio

## Uso local
Para utilizar estos módulos en una instalación local de Odoo, debes colocar este repositorio dentro de la carpeta `modules` de tu entorno Odoo. Luego, al ejecutar Odoo localmente, asegúrate de agregar la ruta de esta carpeta como dependencia en la configuración (`addons_path`) para que los módulos sean detectados y puedan instalarse desde la interfaz de odoo. A continuación se explica la estructura básica de la carpeta `modules`

```html
modules/
├── mi_modulo/              # Carpeta de un módulo Odoo
│   ├── models/             # Lógica y definición de datos
│   ├── views/              # Vistas XML para la interfaz
│   ├── security/           # Permisos y reglas de acceso
│   ├── __init__.py         # Inicializa el módulo y sus submódulos Python
│   └── __manifest__.py     # Información y dependencias del módulo
├── ...                     # Más modulos..
├── README.md               # Documentación general sobre los módulos y cómo usarlos
├── .gitignore              # Archivos y carpetas que Git debe ignorar en el repositorio
└── requirements.txt        # Dependencias Python necesarias para los módulos (si aplica)
```
