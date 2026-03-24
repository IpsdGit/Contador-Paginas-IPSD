# -*- coding: utf-8 -*-
"""
Contador de Páginas PDF - IPSD
--------------------------------------------------------------------
Dependencias:
  pip install customtkinter pandas pypdf openpyxl Pillow
"""
import os
import sys
import threading
import tkinter as tk
from tkinter import filedialog, messagebox
import customtkinter as ctk
import pandas as pd
from pypdf import PdfReader
from PIL import Image

def resource_path(relative_path):
    """Resuelve la ruta a un recurso, compatible con PyInstaller y ejecución directa."""
    try:
        base = sys._MEIPASS  # Carpeta temporal al ejecutar como .exe
    except AttributeError:
        base = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(base, relative_path)

# ---- Configurar customtkinter ----
ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")

class AppContador(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        # Paleta de colores corporativos
        self.COLOR_AZUL = "#003671"  # Azul corporativo VRA
        self.COLOR_AZUL_HOVER = "#002550"  # Azul más oscuro para hover
        self.COLOR_AMARILLO = "#FFC107"  # Amarillo vibrante para resaltar
        self.COLOR_AMARILLO_HOVER = "#FFB300"  # Naranja-amarillento para hover
        self.COLOR_BLANCO = "#FFFFFF"
        self.COLOR_GRIS_CLARO = "#F5F5F5"
        self.COLOR_GRIS = "#666666"
        self.COLOR_GRIS_OSCURO = "#333333"
        self.COLOR_VERDE = "#93BE27"  # Verde UNAH institucional
        self.COLOR_VERDE_OSCURO = "#4A7C10"  # Verde oscuro para texto
        self.COLOR_CONSOLA = "#10121a"  # Azul muy oscuro casi negro

        self.title("IPSD - Contador de Páginas PDF")
        self.resizable(True, True)
        self.minsize(800, 600)

        # Configurar fondo general
        self.configure(fg_color=self.COLOR_GRIS_CLARO)

        # Variables
        self.datos_conteo = []
        self.carpeta_seleccionada = tk.StringVar()
        self.is_processing = False

        # Configurar grid weights para responsividad
        self.grid_rowconfigure(1, weight=1)
        self.grid_rowconfigure(2, weight=0)
        self.grid_columnconfigure(0, weight=1)

        # Cargar imágenes
        self._load_images()

        # Configurar icono de la ventana
        self._set_window_icon()

        # Centrar ventana ANTES de construir UI
        self._centrar_ventana()

        # Construir UI
        self._build_ui()

    def _centrar_ventana(self):
        """Centra la ventana en la pantalla con tamaño específico"""
        # Actualizar antes de calcular
        self.update_idletasks()
        
        # Definir tamaño de la ventana
        window_width = 950
        window_height = 720
        
        # Obtener dimensiones de la pantalla
        screen_width = self.winfo_screenwidth()
        screen_height = self.winfo_screenheight()
        
        # Calcular posición centrada
        x = int((screen_width - window_width) / 2)
        y = int((screen_height - window_height) / 2)
        
        # Establecer geometría con tamaño y posición centrada
        self.geometry(f'{window_width}x{window_height}+{x}+{y}')

    def _load_images(self):
        """Cargar imágenes usando PIL.Image y ctk.CTkImage"""
        # Logo VRA-DC-UNAH para encabezado izquierdo
        try:
            logo_path = resource_path(os.path.join("Assets", "LOGOS-VRA-DC-UNAH (1).png"))
            logo_pil = Image.open(logo_path)
            original_width, original_height = logo_pil.size
            target_height = 70
            aspect_ratio = original_width / original_height
            target_width = int(target_height * aspect_ratio)
            self.logo_ipsd = ctk.CTkImage(
                light_image=logo_pil,
                dark_image=logo_pil,
                size=(target_width, target_height)
            )
        except Exception as e:
            print(f"Error cargando logo VRA-DC-UNAH: {e}")
            self.logo_ipsd = None

        # Logo Principal UNAH para encabezado derecho
        try:
            logo_principal_path = resource_path(os.path.join("Assets", "Logo_Principal.png"))
            logo_principal_pil = Image.open(logo_principal_path).convert("RGBA")
            target_h = 64
            asp = logo_principal_pil.width / logo_principal_pil.height
            target_w = int(target_h * asp)
            self.logo_principal = ctk.CTkImage(
                light_image=logo_principal_pil,
                dark_image=logo_principal_pil,
                size=(target_w, target_h)
            )
        except Exception as e:
            print(f"Error cargando Logo_Principal: {e}")
            self.logo_principal = None

    def _set_window_icon(self):
        """Configurar el icono de la ventana"""
        try:
            ico_path = resource_path(os.path.join("Assets", "Logo_Principal.ico"))
            self.after(200, lambda: self.iconbitmap(ico_path))
        except Exception as e:
            print(f"Error configurando icono de ventana: {e}")

    def _build_ui(self):
        """Construir interfaz completa"""
        self._create_header()
        self._create_main_section()
        self._create_footer()

    def _create_header(self):
        """Crear header moderno con azul corporativo y logos a ambos lados"""
        header_frame = ctk.CTkFrame(
            self, 
            fg_color=self.COLOR_AZUL,
            height=80,
            corner_radius=0
        )
        header_frame.grid(row=0, column=0, sticky="ew")
        header_frame.grid_propagate(False)
        header_frame.pack_propagate(False)

        # Logo VRA-DC-UNAH alineado a la izquierda
        left_frame = tk.Frame(header_frame, bg=self.COLOR_AZUL)
        left_frame.pack(side="left", padx=30, pady=5)

        if hasattr(self, 'logo_ipsd') and self.logo_ipsd:
            logo_label = ctk.CTkLabel(
                left_frame,
                text="",
                image=self.logo_ipsd,
                fg_color=self.COLOR_AZUL
            )
            logo_label.pack()
        else:
            fallback_label = tk.Label(
                left_frame,
                text="IPSD - Contador de Páginas PDF",
                font=("Segoe UI", 12, "bold"),
                bg=self.COLOR_AZUL,
                fg=self.COLOR_BLANCO
            )
            fallback_label.pack()

        # Logo Principal UNAH alineado a la derecha
        if hasattr(self, 'logo_principal') and self.logo_principal:
            right_frame = tk.Frame(header_frame, bg=self.COLOR_AZUL)
            right_frame.pack(side="right", padx=24, pady=8)
            logo_right = ctk.CTkLabel(
                right_frame,
                text="",
                image=self.logo_principal,
                fg_color=self.COLOR_AZUL
            )
            logo_right.pack()

    def _create_main_section(self):
        """Crear sección principal"""
        main_frame = tk.Frame(self, bg=self.COLOR_GRIS_CLARO)
        main_frame.grid(row=1, column=0, sticky="nsew", padx=20, pady=15)
        main_frame.grid_columnconfigure(0, weight=1)
        main_frame.grid_rowconfigure(4, weight=1)
        
        # Título y descripción
        self._create_title_section(main_frame)
        
        # Card de selección de carpeta
        self._create_folder_card(main_frame)
        
        # Barra de progreso
        self._create_progress_bar(main_frame)
        
        # Botones de acción
        self._create_action_buttons(main_frame)
        
        # Log de actividad
        self._create_log_section(main_frame)

    def _create_title_section(self, parent):
        """Crear sección de título y descripción"""
        title_frame = tk.Frame(parent, bg=self.COLOR_GRIS_CLARO)
        title_frame.grid(row=0, column=0, sticky="ew", pady=(0, 12))
        
        title_label = tk.Label(
            title_frame,
            text="Contador de Páginas PDF",
            font=("Segoe UI", 14, "bold"),
            bg=self.COLOR_GRIS_CLARO,
            fg=self.COLOR_GRIS_OSCURO
        )
        title_label.pack(anchor="w")
        
        desc_label = tk.Label(
            title_frame,
            text="Selecciona una carpeta para escanear todos los archivos PDF y contar sus páginas. Genera reportes detallados en Excel.",
            font=("Segoe UI", 9),
            bg=self.COLOR_GRIS_CLARO,
            fg=self.COLOR_GRIS,
            anchor="w",
            justify="left",
            wraplength=800
        )
        desc_label.pack(fill="x", anchor="w", pady=(3, 0))

    def _create_folder_card(self, parent):
        """Crear tarjeta de selección de carpeta"""
        card_frame = tk.Frame(parent, bg=self.COLOR_GRIS_CLARO)
        card_frame.grid(row=1, column=0, sticky="ew", pady=(0, 12))
        
        # Card principal con customtkinter
        card = ctk.CTkFrame(
            card_frame,
            fg_color=self.COLOR_BLANCO,
            corner_radius=12,
            border_width=1,
            border_color="#E0E0E0"
        )
        card.pack(fill="x", expand=True)
        
        # Header
        header = tk.Frame(card, bg=self.COLOR_BLANCO)
        header.pack(fill="x", padx=16, pady=(16, 8))
        
        title_label = tk.Label(
            header,
            text="📁 Carpeta Raíz",
            font=("Segoe UI", 11, "bold"),
            bg=self.COLOR_BLANCO,
            fg=self.COLOR_GRIS_OSCURO
        )
        title_label.pack(side="left")
        
        badge_label = tk.Label(
            header,
            text=".pdf",
            font=("Segoe UI", 8),
            bg="#F5F5F5",
            fg=self.COLOR_GRIS,
            padx=8,
            pady=3
        )
        badge_label.pack(side="right")
        
        # Contenido
        content = tk.Frame(card, bg=self.COLOR_BLANCO)
        content.pack(fill="x", padx=16, pady=(0, 16))
        
        # Botón de selección
        btn_select = ctk.CTkButton(
            content,
            text="🔍  Seleccionar Carpeta",
            command=self.seleccionar_carpeta,
            fg_color=self.COLOR_AZUL,
            hover_color=self.COLOR_AZUL_HOVER,
            font=("Segoe UI", 11, "bold"),
            height=40,
            corner_radius=8
        )
        btn_select.pack(fill="x", pady=(0, 8))
        
        # Label para mostrar carpeta seleccionada
        self.carpeta_label = tk.Label(
            content,
            textvariable=self.carpeta_seleccionada,
            font=("Segoe UI", 9),
            bg=self.COLOR_BLANCO,
            fg=self.COLOR_GRIS,
            anchor="w",
            justify="left"
        )
        self.carpeta_label.pack(fill="x")

    def _create_progress_bar(self, parent):
        """Crear barra de progreso"""
        progress_frame = tk.Frame(parent, bg=self.COLOR_GRIS_CLARO)
        progress_frame.grid(row=2, column=0, sticky="ew", pady=(0, 12))
        
        self.progreso = ctk.CTkProgressBar(
            progress_frame,
            progress_color=self.COLOR_AMARILLO,
            fg_color="#E0E0E0",
            height=8,
            corner_radius=4
        )
        self.progreso.pack(fill="x")
        self.progreso.set(0)

    def _create_action_buttons(self, parent):
        """Crear botones de acción"""
        btn_frame = tk.Frame(parent, bg=self.COLOR_GRIS_CLARO)
        btn_frame.grid(row=3, column=0, sticky="ew", pady=(0, 12))
        btn_frame.grid_columnconfigure((0, 1, 2), weight=1)
        
        self.btn_procesar = ctk.CTkButton(
            btn_frame,
            text="▶  Procesar PDFs",
            command=self.iniciar_conteo_hilo,
            fg_color=self.COLOR_AMARILLO,
            hover_color=self.COLOR_AMARILLO_HOVER,
            text_color=self.COLOR_AZUL,
            font=("Segoe UI", 11, "bold"),
            height=42,
            corner_radius=8
        )
        self.btn_procesar.grid(row=0, column=0, padx=(0, 6), sticky="ew")
        
        self.btn_exportar = ctk.CTkButton(
            btn_frame,
            text="📊  Exportar Excel",
            command=self.exportar_excel,
            state="disabled",
            fg_color=self.COLOR_VERDE_OSCURO,
            hover_color="#3A6308",
            text_color=self.COLOR_BLANCO,
            font=("Segoe UI", 11, "bold"),
            height=42,
            corner_radius=8
        )
        self.btn_exportar.grid(row=0, column=1, padx=(3, 3), sticky="ew")
        
        self.btn_limpiar = ctk.CTkButton(
            btn_frame,
            text="🔄  Nueva Consulta",
            command=self.limpiar_interfaz,
            fg_color="#666666",
            hover_color="#555555",
            font=("Segoe UI", 11, "bold"),
            height=42,
            corner_radius=8
        )
        self.btn_limpiar.grid(row=0, column=2, padx=(6, 0), sticky="ew")

    def _create_log_section(self, parent):
        """Crear sección de log"""
        log_frame = ctk.CTkFrame(
            parent,
            fg_color=self.COLOR_BLANCO,
            corner_radius=12,
            border_width=1,
            border_color="#E0E0E0"
        )
        log_frame.grid(row=4, column=0, sticky="nsew")
        log_frame.grid_columnconfigure(0, weight=1)
        log_frame.grid_rowconfigure(1, weight=1)
        
        # Header
        log_header = tk.Frame(log_frame, bg=self.COLOR_BLANCO)
        log_header.grid(row=0, column=0, sticky="ew", padx=16, pady=(12, 8))
        
        log_title = tk.Label(
            log_header,
            text="📋 Registro de Actividad",
            font=("Segoe UI", 10, "bold"),
            bg=self.COLOR_BLANCO,
            fg=self.COLOR_GRIS_OSCURO
        )
        log_title.pack(side="left")
        
        # Textbox con scroll
        log_content = tk.Frame(log_frame, bg=self.COLOR_BLANCO)
        log_content.grid(row=1, column=0, sticky="nsew", padx=16, pady=(0, 16))
        log_content.grid_columnconfigure(0, weight=1)
        log_content.grid_rowconfigure(0, weight=1)
        
        self.log_text = ctk.CTkTextbox(
            log_content,
            font=("Consolas", 10),
            fg_color=self.COLOR_CONSOLA,
            text_color="#FFFFFF",
            corner_radius=8,
            wrap="word"
        )
        self.log_text.grid(row=0, column=0, sticky="nsew")

    def _create_footer(self):
        """Crear footer institucional en la parte inferior"""
        footer_frame = ctk.CTkFrame(
            self,
            fg_color=self.COLOR_BLANCO,
            height=70,
            corner_radius=0
        )
        footer_frame.grid(row=2, column=0, sticky="ew")
        footer_frame.grid_propagate(False)
        
        # Contenedor interno para centrar el texto
        content_frame = tk.Frame(footer_frame, bg=self.COLOR_BLANCO)
        content_frame.pack(expand=True)
        
        # Texto institucional centrado
        label1 = tk.Label(
            content_frame,
            text="Universidad Nacional Autónoma de Honduras",
            font=("Segoe UI", 9, "bold"),
            bg=self.COLOR_BLANCO,
            fg=self.COLOR_GRIS_OSCURO
        )
        label1.pack(pady=(2, 0))
        
        label2 = tk.Label(
            content_frame,
            text="Vicerrectoría Académica",
            font=("Segoe UI", 8),
            bg=self.COLOR_BLANCO,
            fg=self.COLOR_GRIS
        )
        label2.pack(pady=(2, 0))
        
        label3 = tk.Label(
            content_frame,
            text="Instituto de Profesionalización y Superación Docente",
            font=("Segoe UI", 8),
            bg=self.COLOR_BLANCO,
            fg=self.COLOR_GRIS
        )
        label3.pack(pady=(2, 2))

    # Métodos de funcionalidad

    # Métodos de funcionalidad
    
    def log(self, mensaje):
        """Añadir mensaje al log"""
        self.log_text.insert("end", mensaje + "\n")
        self.log_text.see("end")
        self.update_idletasks()

    def seleccionar_carpeta(self):
        """Seleccionar carpeta raíz"""
        carpeta = filedialog.askdirectory(title="Seleccionar Carpeta con archivos PDF")
        if carpeta:
            self.carpeta_seleccionada.set(f"📂  {carpeta}")
            self.log(f"✓ Carpeta seleccionada: {carpeta}\n")

    def limpiar_interfaz(self):
        """Limpiar interfaz para nueva consulta"""
        self.log_text.delete("1.0", "end")
        self.progreso.set(0)
        self.datos_conteo = []
        self.carpeta_seleccionada.set("")
        self.btn_exportar.configure(state="disabled")
        self.btn_procesar.configure(state="normal")
        self.log("🔄 Interfaz limpia. Lista para nueva consulta.\n")

    def iniciar_conteo_hilo(self):
        """Iniciar proceso de conteo en un hilo separado"""
        if not self.carpeta_seleccionada.get():
            messagebox.showwarning("Advertencia", "Por favor selecciona una carpeta primero.")
            return
        
        carpeta = self.carpeta_seleccionada.get().replace("📂  ", "")
        self.log_text.delete("1.0", "end")
        self.progreso.set(0)
        self.datos_conteo = []
        self.btn_procesar.configure(state="disabled")
        self.btn_exportar.configure(state="disabled")
        self.is_processing = True
        
        threading.Thread(target=self.procesar_recursivo, args=(carpeta,), daemon=True).start()

    def procesar_recursivo(self, raiz):
        """Procesar archivos PDF recursivamente"""
        self.log("=" * 80)
        self.log("🚀 INICIANDO ESCANEO DE ARCHIVOS PDF")
        self.log("=" * 80 + "\n")
        self.log(f"📁 Carpeta raíz: {raiz}\n")
        self.log("🔍 Buscando archivos PDF...")
        
        lista_pdfs = []
        resumen_carpetas = {} 

        for root, _, files in os.walk(raiz):
            for file in sorted(files):
                if file.lower().endswith(".pdf"):
                    lista_pdfs.append(os.path.join(root, file))

        if not lista_pdfs:
            self.log("\n⚠️  No se encontraron archivos PDF en la carpeta seleccionada.\n")
            self.btn_procesar.configure(state="normal")
            self.is_processing = False
            return

        self.log(f"✓ Encontrados {len(lista_pdfs)} archivos PDF\n")
        self.log("=" * 80)
        self.log("📊 PROCESANDO ARCHIVOS")
        self.log("=" * 80 + "\n")

        total_general_paginas = 0
        total_general_archivos = len(lista_pdfs)
        carpeta_actual = ""
        contador_por_carpeta = 0
        
        for i, ruta in enumerate(lista_pdfs):
            try:
                lector = PdfReader(ruta)
                pags = len(lector.pages)
                total_general_paginas += pags
                
                nombre_archivo = os.path.basename(ruta)
                nombre_carpeta = os.path.basename(os.path.dirname(ruta))
                
                if nombre_carpeta != carpeta_actual:
                    if carpeta_actual:
                        self.log("")  # Línea en blanco entre carpetas
                    carpeta_actual = nombre_carpeta
                    contador_por_carpeta = 1
                    self.log(f"📂 Carpeta: {nombre_carpeta}")
                    self.log("-" * 80)
                else:
                    contador_por_carpeta += 1
                
                if nombre_carpeta not in resumen_carpetas:
                    resumen_carpetas[nombre_carpeta] = {'paginas': 0, 'archivos': 0}
                
                resumen_carpetas[nombre_carpeta]['paginas'] += pags
                resumen_carpetas[nombre_carpeta]['archivos'] += 1
                
                self.datos_conteo.append({
                    "Carpeta": nombre_carpeta,
                    "Índice Carpeta": contador_por_carpeta,
                    "Archivo": nombre_archivo,
                    "Páginas": pags,
                    "Ruta": ruta
                })
                
                self.log(f"  {contador_por_carpeta:3d}. {nombre_archivo[:60]:<60} │ {pags:4d} págs.")
            
            except Exception as e:
                self.log(f"  ❌ Error en {os.path.basename(ruta)}: {str(e)}")

            self.progreso.set((i + 1) / total_general_archivos)
        
        # Resumen por carpetas
        self.log("\n" + "=" * 80)
        self.log("📊 RESUMEN POR CARPETAS")
        self.log("=" * 80)
        self.log(f"{'CARPETA':<40} │ {'ARCHIVOS':>10} │ {'PÁGINAS':>12}")
        self.log("-" * 80)
        
        for carpeta, info in sorted(resumen_carpetas.items()):
            carpeta_display = carpeta[:37] + "..." if len(carpeta) > 40 else carpeta
            self.log(f"{carpeta_display:<40} │ {info['archivos']:>10} │ {info['paginas']:>12}")
        
        # Total general
        self.log("=" * 80)
        self.log(f"{'TOTAL GENERAL':<40} │ {total_general_archivos:>10} │ {total_general_paginas:>12}")
        self.log("=" * 80 + "\n")
        self.log("✅ Proceso completado exitosamente!\n")
        
        self.btn_exportar.configure(state="normal")
        self.btn_procesar.configure(state="normal")
        self.is_processing = False
        
        messagebox.showinfo(
            "Proceso Completado", 
            f"✅ Escaneo finalizado exitosamente\n\n"
            f"📁 Total de archivos: {total_general_archivos}\n"
            f"📄 Total de páginas: {total_general_paginas}\n\n"
            f"Puedes exportar el reporte a Excel ahora."
        )

    def exportar_excel(self):
        """Exportar resultados a Excel"""
        if not self.datos_conteo:
            messagebox.showwarning("Advertencia", "No hay datos para exportar. Procesa archivos PDF primero.")
            return
        
        from datetime import datetime
        fecha_actual = datetime.now().strftime("%d%m%Y_%H%M%S")
        
        ruta_guardar = filedialog.asksaveasfilename(
            defaultextension=".xlsx",
            filetypes=[("Excel files", "*.xlsx")],
            title="Guardar reporte PDF - IPSD",
            initialfile=f"Contador_PDFs_IPSD_{fecha_actual}.xlsx"
        )
        
        if ruta_guardar:
            try:
                self.log("📊 Generando reporte Excel...")
                
                # 1. Crear DataFrame del detalle
                df_detalle = pd.DataFrame(self.datos_conteo)

                # 2. Crear DataFrame del resumen
                df_resumen = df_detalle.groupby('Carpeta').agg(
                    Total_PDFs=('Archivo', 'count'),
                    Total_Paginas=('Páginas', 'sum')
                ).reset_index()

                # 3. Exportar a Excel con dos hojas
                with pd.ExcelWriter(ruta_guardar, engine='openpyxl') as writer:
                    df_detalle.to_excel(writer, sheet_name='Detalle de Archivos', index=False)
                    df_resumen.to_excel(writer, sheet_name='Resumen por Carpeta', index=False)

                self.log(f"✅ Reporte guardado: {os.path.basename(ruta_guardar)}\n")
                
                messagebox.showinfo(
                    "Guardado Exitoso", 
                    f"✅ Reporte Excel generado correctamente!\n\n"
                    f"📁 Archivo: {os.path.basename(ruta_guardar)}\n"
                    f"📊 Hojas: Detalle de Archivos y Resumen por Carpeta"
                )
            except Exception as e:
                self.log(f"❌ Error al guardar: {str(e)}\n")
                messagebox.showerror("Error", f"No se pudo guardar el archivo:\n{str(e)}")


if __name__ == "__main__":
    app = AppContador()
    app.mainloop()
