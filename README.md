# 📊 Contador de Páginas PDF - IPSD

Aplicación de escritorio profesional para contar páginas de archivos PDF organizados en carpetas, con diseño corporativo UNAH-IPSD.

## 🎨 Características de Diseño

- **Interfaz moderna**: Diseño profesional con paleta corporativa VRA-DC-UNAH
- **Colores institucionales**: Azul corporativo (#003671), Verde UNAH (#93BE27) y Amarillo (#FFC107)
- **Logo institucional**: Header con logo VRA-DC-UNAH
- **Cards elegantes**: Tarjetas con bordes redondeados y sombras sutiles
- **Tema claro**: Interfaz luminosa y profesional

## 🚀 Características Funcionales

- **Exploración recursiva** de carpetas y subcarpetas
- **Conteo automático** de páginas por archivo PDF
- **Resumen por carpeta** con totales de archivos y páginas
- **Exportación a Excel** con dos hojas:
  - Detalle de todos los archivos
  - Resumen de totales por carpeta
- **Barra de progreso** visual durante el procesamiento
- **Log detallado** con fondo oscuro para mejor visualización

## 📋 Requisitos

- Python 3.8 o superior
- Dependencias listadas en `requirements.txt`

## 🔧 Instalación

1. Instala las dependencias:
```bash
pip install -r requirements.txt
```

O con el entorno virtual:
```bash
.venv\Scripts\pip install -r requirements.txt
```


## ▶️ Uso

### Método 1: Usar el script de inicio (Recomendado)
Simplemente haz doble clic en **run.bat**

### Método 2: Línea de comandos
```bash
.venv\Scripts\python.exe ContadordePaginas_pdf.py
```

### Pasos en la aplicación:
1. Haz clic en **"🔍 Seleccionar Carpeta"**
2. Selecciona la carpeta raíz que contiene los PDFs
3. Haz clic en **"▶ Procesar PDFs"** para iniciar el escaneo
4. Espera a que termine el procesamiento (verás el progreso en tiempo real)
5. Revisa los resultados en el registro de actividad
6. Haz clic en **"📊 Exportar Excel"** para guardar el reporte
7. Si deseas procesar otra carpeta, usa **"🔄 Nueva Consulta"**
3. Selecciona la carpeta que contiene los PDFs
4. Espera a que termine el escaneo
5. Revisa los resultados en la consola de la aplicación
6. Opcionalmente, haz clic en **"Exportar Reporte Excel"** para guardar los resultados

## 📊 Formato del Reporte Excel

El archivo Excel generado contiene dos hojas:

### Hoja 1: Detalle de Archivos
- Carpeta
- Índice Carpeta (numeración secuencial por carpeta)
- Archivo
- Páginas
- Ruta completa

### Hoja 2: Resumen por Carpeta
- Carpeta
- Total PDFs
- Total Páginas

## 🛠️ Tecnologías Utilizadas

- **Python 3.14**: Lenguaje de programación
- **CustomTkinter 5.2.2**: Interfaz gráfica moderna
- **pandas 3.0.1**: Manejo de datos y exportación a Excel
- **pypdf 6.7.5**: Lectura de archivos PDF
- **openpyxl 3.1.5**: Soporte para archivos Excel
- **Pillow 12.1.1**: Procesamiento de imágenes y logos

## 🎨 Estructura de Archivos

```
Contador de páginas PDF/
│
├── Assets/                          # Recursos gráficos
│   ├── LOGOS-VRA-DC-UNAH (1).png   # Logo institucional
│   ├── Logo_Principal.ico          # Icono de la aplicación
│   └── Logo_Principal_Transparent.png
│
├── .venv/                           # Entorno virtual de Python
├── ContadordePaginas_pdf.py        # Código principal
├── requirements.txt                # Dependencias del proyecto
├── run.bat                         # Script de ejecución rápida
├── README.md                       # Documentación
└── .gitignore                      # Archivos ignorados por Git
```

## 📝 Notas

- La aplicación procesa archivos con extensión `.pdf` (case-insensitive)
- Se muestran estadísticas en tiempo real durante el procesamiento
- Los errores de lectura se registran en el log sin detener el proceso
- El diseño sigue la línea gráfica corporativa VRA-DC-UNAH/IPSD
- Los reportes de Excel se generan con fecha y hora automática

## 💡 Características Adicionales

- **Procesamiento en segundo plano**: No bloquea la interfaz durante el escaneo
- **Detección automática**: Encuentra PDFs en todas las subcarpetas
- **Mensajes informativos**: Notificaciones claras del estado del proceso
- **Registro detallado**: Log completo de todas las operaciones

## 👨‍💻 Autor

Desarrollado para IPSD - Instituto de Perfeccionamiento y Superación del Docente
Universidad Nacional Autónoma de Honduras (UNAH)
