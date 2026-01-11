"""
Editor de Notas - Aplicación de escritorio con interfaz gráfica
Mejoras incluidas:
- Detección de cambios sin guardar
- Guardar como... separado
- Menú Editar con cortar, copiar, pegar
- Confirmación antes de salir si hay cambios
- Atajos de teclado
"""
import tkinter as tk
from tkinter import filedialog, messagebox


class EditorNotas(tk.Tk):
    def __init__(self):
        super().__init__()
        
        self.title("Editor de Notas - Sin guardar")
        self.geometry("700x500")
        
        # Variables de estado
        self.archivo_actual = None  # Ruta del archivo actual
        self.modificado = False  # Flag de cambios sin guardar
        self.contenido_guardado = ""  # Contenido del último guardado
        
        # Crear área de texto con scrollbar
        self.crear_area_texto()
        
        # Crear menú
        self.crear_menu()
        
        # Configurar atajos de teclado
        self.configurar_atajos()
        
        # Detectar cuando se cierra la ventana
        self.protocol("WM_DELETE_WINDOW", self.salir_aplicacion)
        
        # Detectar cambios en el texto
        self.text_area.bind("<KeyRelease>", self.detectar_cambios)
        self.text_area.bind("<Button-1>", self.detectar_cambios)
        
        # Menú contextual (clic derecho)
        self.crear_menu_contextual()

    def crear_area_texto(self):
        """Crea el área de texto con scrollbar"""
        # Frame contenedor
        frame = tk.Frame(self)
        frame.pack(expand=True, fill=tk.BOTH, padx=2, pady=2)
        
        # Scrollbar vertical
        scrollbar = tk.Scrollbar(frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Área de texto
        self.text_area = tk.Text(
            frame,
            wrap=tk.WORD,
            yscrollcommand=scrollbar.set,
            font=("Consolas", 11),
            undo=True  # Permitir deshacer/rehacer
        )
        self.text_area.pack(expand=True, fill=tk.BOTH)
        scrollbar.config(command=self.text_area.yview)
        
        # Establecer foco en el área de texto
        self.text_area.focus_set()

    def crear_menu(self):
        """Crea la barra de menús"""
        menubar = tk.Menu(self)
        
        # Menú Archivo
        filemenu = tk.Menu(menubar, tearoff=0)
        filemenu.add_command(label="Nuevo", command=self.nuevo_archivo, accelerator="Ctrl+N")
        filemenu.add_command(label="Abrir", command=self.abrir_archivo, accelerator="Ctrl+O")
        filemenu.add_separator()
        filemenu.add_command(label="Guardar", command=self.guardar_archivo, accelerator="Ctrl+S")
        filemenu.add_command(label="Guardar como...", command=self.guardar_como, accelerator="Ctrl+Shift+S")
        filemenu.add_separator()
        filemenu.add_command(label="Salir", command=self.salir_aplicacion, accelerator="Ctrl+Q")
        menubar.add_cascade(label="Archivo", menu=filemenu)
        
        # Menú Editar
        editmenu = tk.Menu(menubar, tearoff=0)
        editmenu.add_command(label="Deshacer", command=self.deshacer, accelerator="Ctrl+Z")
        editmenu.add_command(label="Rehacer", command=self.rehacer, accelerator="Ctrl+Y")
        editmenu.add_separator()
        editmenu.add_command(label="Cortar", command=self.cortar, accelerator="Ctrl+X")
        editmenu.add_command(label="Copiar", command=self.copiar, accelerator="Ctrl+C")
        editmenu.add_command(label="Pegar", command=self.pegar, accelerator="Ctrl+V")
        editmenu.add_separator()
        editmenu.add_command(label="Seleccionar todo", command=self.seleccionar_todo, accelerator="Ctrl+A")
        menubar.add_cascade(label="Editar", menu=editmenu)
        
        # Menú Ayuda
        helpmenu = tk.Menu(menubar, tearoff=0)
        helpmenu.add_command(label="Acerca de", command=self.mostrar_acerca)
        menubar.add_cascade(label="Ayuda", menu=helpmenu)
        
        self.config(menu=menubar)

    def crear_menu_contextual(self):
        """Crea el menú contextual (clic derecho)"""
        self.menu_contextual = tk.Menu(self, tearoff=0)
        self.menu_contextual.add_command(label="Cortar", command=self.cortar)
        self.menu_contextual.add_command(label="Copiar", command=self.copiar)
        self.menu_contextual.add_command(label="Pegar", command=self.pegar)
        self.menu_contextual.add_separator()
        self.menu_contextual.add_command(label="Seleccionar todo", command=self.seleccionar_todo)
        
        # Vincular menú contextual al área de texto
        self.text_area.bind("<Button-3>", self.mostrar_menu_contextual)

    def mostrar_menu_contextual(self, event):
        """Muestra el menú contextual en la posición del clic"""
        try:
            self.menu_contextual.tk_popup(event.x_root, event.y_root)
        finally:
            self.menu_contextual.grab_release()

    def configurar_atajos(self):
        """Configura los atajos de teclado"""
        self.bind("<Control-n>", lambda e: self.nuevo_archivo())
        self.bind("<Control-o>", lambda e: self.abrir_archivo())
        self.bind("<Control-s>", lambda e: self.guardar_archivo())
        self.bind("<Control-S>", lambda e: self.guardar_como())  # Ctrl+Shift+S
        self.bind("<Control-q>", lambda e: self.salir_aplicacion())

    def detectar_cambios(self, event=None):
        """Detecta si el texto ha sido modificado"""
        contenido_actual = self.text_area.get(1.0, tk.END)
        if contenido_actual != self.contenido_guardado:
            if not self.modificado:
                self.modificado = True
                self.actualizar_titulo()
        else:
            if self.modificado:
                self.modificado = False
                self.actualizar_titulo()

    def actualizar_titulo(self):
        """Actualiza el título de la ventana según el estado"""
        if self.archivo_actual:
            nombre_archivo = self.archivo_actual.split("/")[-1].split("\\")[-1]
            if self.modificado:
                self.title(f"Editor de Notas - {nombre_archivo} *")
            else:
                self.title(f"Editor de Notas - {nombre_archivo}")
        else:
            if self.modificado:
                self.title("Editor de Notas - Sin guardar *")
            else:
                self.title("Editor de Notas - Sin guardar")

    def nuevo_archivo(self):
        """Crea un nuevo archivo"""
        if self.confirmar_cambios_pendientes():
            return
        
        self.text_area.delete(1.0, tk.END)
        self.archivo_actual = None
        self.contenido_guardado = ""
        self.modificado = False
        self.actualizar_titulo()

    def abrir_archivo(self):
        """Abre un archivo existente"""
        if self.confirmar_cambios_pendientes():
            return
        
        filepath = filedialog.askopenfilename(
            filetypes=[
                ("Archivos de texto", "*.txt"),
                ("Python", "*.py"),
                ("HTML", "*.html"),
                ("Todos los archivos", "*.*")
            ]
        )
        
        if not filepath:
            return
        
        try:
            with open(filepath, "r", encoding="utf-8") as file:
                contenido = file.read()
            
            self.text_area.delete(1.0, tk.END)
            self.text_area.insert(tk.END, contenido)
            self.archivo_actual = filepath
            self.contenido_guardado = contenido
            self.modificado = False
            self.actualizar_titulo()
            
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo abrir el archivo:\n{e}")

    def guardar_archivo(self):
        """Guarda el archivo actual o muestra diálogo si es nuevo"""
        if self.archivo_actual:
            # Guardar en el archivo actual
            self.guardar_contenido(self.archivo_actual)
        else:
            # Mostrar diálogo "Guardar como"
            self.guardar_como()

    def guardar_como(self):
        """Muestra diálogo para guardar como nuevo archivo"""
        filepath = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[
                ("Archivos de texto", "*.txt"),
                ("Python", "*.py"),
                ("HTML", "*.html"),
                ("Todos los archivos", "*.*")
            ]
        )
        
        if filepath:
            self.guardar_contenido(filepath)
            self.archivo_actual = filepath

    def guardar_contenido(self, filepath):
        """Guarda el contenido en el archivo especificado"""
        try:
            contenido = self.text_area.get(1.0, tk.END)
            
            # Eliminar el último carácter si es un salto de línea final
            if contenido.endswith('\n'):
                contenido = contenido[:-1]
            
            with open(filepath, "w", encoding="utf-8") as file:
                file.write(contenido)
            
            self.contenido_guardado = contenido
            self.modificado = False
            self.actualizar_titulo()
            messagebox.showinfo("Guardado", f"Archivo guardado:\n{filepath}")
            
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo guardar el archivo:\n{e}")

    def confirmar_cambios_pendientes(self):
        """
        Pregunta si desea guardar cambios antes de continuar.
        Retorna True si se cancela la operación.
        """
        if self.modificado:
            respuesta = messagebox.askyesnocancel(
                "Cambios sin guardar",
                "¿Desea guardar los cambios antes de continuar?"
            )
            
            if respuesta is None:  # Cancelar
                return True
            elif respuesta:  # Sí, guardar
                self.guardar_archivo()
                # Si canceló el guardar, cancelar también la operación
                if self.modificado:
                    return True
        
        return False

    def salir_aplicacion(self):
        """Maneja el cierre de la aplicación"""
        if not self.confirmar_cambios_pendientes():
            self.quit()

    # Métodos del menú Editar
    def deshacer(self):
        """Deshace la última acción"""
        try:
            self.text_area.edit_undo()
        except tk.TclError:
            pass  # No hay nada que deshacer

    def rehacer(self):
        """Rehace la última acción deshecha"""
        try:
            self.text_area.edit_redo()
        except tk.TclError:
            pass  # No hay nada que rehacer

    def cortar(self):
        """Corta el texto seleccionado"""
        self.text_area.event_generate("<<Cut>>")

    def copiar(self):
        """Copia el texto seleccionado"""
        self.text_area.event_generate("<<Copy>>")

    def pegar(self):
        """Pega el texto del portapapeles"""
        self.text_area.event_generate("<<Paste>>")

    def seleccionar_todo(self):
        """Selecciona todo el texto"""
        self.text_area.tag_add(tk.SEL, "1.0", tk.END)
        self.text_area.mark_set(tk.INSERT, "1.0")
        self.text_area.see(tk.INSERT)

    def mostrar_acerca(self):
        """Muestra información acerca de la aplicación"""
        messagebox.showinfo(
            "Acerca de Editor de Notas",
            "Editor de Notas v1.0\n\n"
            "Un editor de texto simple con interfaz gráfica.\n\n"
            "Características:\n"
            "- Guardar/abrir archivos\n"
            "- Detección de cambios sin guardar\n"
            "- Cortar, copiar, pegar\n"
            "- Deshacer/Rehacer\n"
            "- Atajos de teclado\n\n"
            "Desarrollado con Python y Tkinter"
        )


if __name__ == "__main__":
    app = EditorNotas()
    app.mainloop()
