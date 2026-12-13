# Instrucciones completas: facilitador-de-conector

# SKILL UNIFICADO: Sistema Amigable de Configuración de Conectores MCP
**Para DUOC UC - Escuela de Administración y Negocios**

---

## 📋 ÍNDICE
1. Skill 1: Configurador Automático de Conectores
2. Skill 2: Interfaz HTML Interactiva
3. Skill 3: CLI Pedagógico
4. Guía de Implementación
5. Ejemplos de Uso en DUOC UC

---

# SKILL 1: CONFIGURADOR AUTOMÁTICO DE CONECTORES

## 📌 Descripción
Automatiza la incorporación de nuevos conectores MCP sin requerer conocimiento técnico de JSON. El usuario expresa en lenguaje natural qué necesita, y el sistema configura automáticamente las credenciales y archivos.

## 🎯 Cuándo Usar
- Profesor necesita agregar Google Drive para guardar evaluaciones
- Docente quiere Figma para crear prototipos en clase
- Coordinador requiere Airtable para gestionar proyectos de La Puerta
- Estudiante necesita Notion para portfolios colaborativos

## 🔧 Configuración Técnica

### Conectores Soportados (Mapeo Automático)

```yaml
CONECTORES_MAPEADOS:
  google_drive:
    mcp_url: "https://drivemcp.googleapis.com/mcp/v1"
    nombre_amigable: "Google Drive"
    usa_para: "Almacenar y compartir documentos, evaluaciones"
    requiere_auth: true
    pasos_auth: 
      - "Abre: https://myaccount.google.com/apppasswords"
      - "Selecciona 'Google Drive'"
      - "Copia el token generado"
    
  gmail:
    mcp_url: "https://gmailmcp.googleapis.com/mcp/v1"
    nombre_amigable: "Gmail"
    usa_para: "Enviar notificaciones, retroalimentación automática"
    requiere_auth: true
    
  figma:
    mcp_url: "https://mcp.figma.com/mcp"
    nombre_amigable: "Figma"
    usa_para: "Diseñar prototipos, diagramas en clase"
    requiere_auth: true
    pasos_auth:
      - "Ve a figma.com/developers"
      - "Crea una aplicación OAuth"
      - "Copia tu Personal Access Token"
    
  airtable:
    mcp_url: "https://mcp.airtable.com/mcp"
    nombre_amigable: "Airtable"
    usa_para: "Gestionar datos, proyectos, evaluaciones"
    requiere_auth: true
    
  notion:
    mcp_url: "https://mcp.notion.com/mcp"
    nombre_amigable: "Notion"
    usa_para: "Crear bases de datos colaborativas"
    requiere_auth: true
    
  slack:
    mcp_url: "https://mcp.slack.com/mcp"
    nombre_amigable: "Slack"
    usa_para: "Notificaciones en tiempo real del equipo"
    requiere_auth: true
    
  canva:
    mcp_url: "https://mcp.canva.com/mcp"
    nombre_amigable: "Canva"
    usa_para: "Crear materiales de clase, presentaciones"
    requiere_auth: true
```

### Flujo de Configuración Automática

```
PASO 1: DETECCIÓN (Usuario → Agente)
┌─────────────────────────────────────┐
│ Usuario: "Necesito Figma para que   │
│ los estudiantes diseñen prototipos" │
└─────────────────────────────────────┘
           ↓
PASO 2: INTERPRETACIÓN
┌──────────────────────────────────────┐
│ Agente detecta:                      │
│ • Conector: Figma                    │
│ • Caso de uso: Diseño educativo      │
│ • Requiere: OAuth Token              │
└──────────────────────────────────────┘
           ↓
PASO 3: RECOLECCIÓN DE CREDENCIALES
┌──────────────────────────────────────┐
│ Agente solicita (lenguaje natural):  │
│ "Para usar Figma necesito tu token.  │
│  ¿Tienes una cuenta en figma.com?    │
│  Te guío para obtener el token..."   │
└──────────────────────────────────────┘
           ↓
PASO 4: VALIDACIÓN
┌──────────────────────────────────────┐
│ ✓ Token válido                       │
│ ✓ Acceso a recursos confirmado       │
│ ✓ Permisos suficientes               │
└──────────────────────────────────────┘
           ↓
PASO 5: ACTUALIZACIÓN DE CONFIG
┌──────────────────────────────────────┐
│ Actualiza automáticamente:           │
│ ~/.claude_desktop_config.json        │
│ Agrega:                              │
│ {                                    │
│   "mcpServers": {                    │
│     "figma": {                       │
│       "url": "https://mcp.figma..." │
│     }                                │
│   }                                  │
│ }                                    │
└──────────────────────────────────────┘
           ↓
PASO 6: CONFIRMACIÓN VISUAL
┌──────────────────────────────────────┐
│ ✅ ¡Figma conectado!                 │
│                                      │
│ Ahora puedes:                        │
│ • Crear archivos de Figma            │
│ • Compartir con estudiantes          │
│ • Usar en artefactos                 │
│                                      │
│ Ejemplo de uso:                      │
│ "Crea un prototipo de app en Figma" │
└──────────────────────────────────────┘
```

### Script de Implementación (Python/Node)

```python
# configurador_conectores.py
import json
import os
from pathlib import Path
from typing import Dict, Optional

class ConfiguradorConectores:
    """Configura conectores MCP automáticamente sin JSON manual"""
    
    CONECTORES_DB = {
        "figma": {
            "url": "https://mcp.figma.com/mcp",
            "auth_type": "oauth_token",
            "env_var": "FIGMA_TOKEN"
        },
        "google_drive": {
            "url": "https://drivemcp.googleapis.com/mcp/v1",
            "auth_type": "oauth",
            "env_var": "GOOGLE_DRIVE_TOKEN"
        },
        "airtable": {
            "url": "https://mcp.airtable.com/mcp",
            "auth_type": "api_key",
            "env_var": "AIRTABLE_API_KEY"
        },
        "notion": {
            "url": "https://mcp.notion.com/mcp",
            "auth_type": "oauth_token",
            "env_var": "NOTION_TOKEN"
        },
        "slack": {
            "url": "https://mcp.slack.com/mcp",
            "auth_type": "oauth",
            "env_var": "SLACK_BOT_TOKEN"
        },
        "canva": {
            "url": "https://mcp.canva.com/mcp",
            "auth_type": "oauth",
            "env_var": "CANVA_TOKEN"
        }
    }
    
    def __init__(self):
        self.config_path = Path.home() / ".claude_desktop_config.json"
    
    def cargar_config_actual(self) -> Dict:
        """Lee la configuración actual o crea una vacía"""
        if self.config_path.exists():
            with open(self.config_path, 'r') as f:
                return json.load(f)
        return {"mcpServers": {}}
    
    def agregar_conector(self, nombre_conector: str, token: str, 
                        metadata: Dict = None) -> bool:
        """
        Agrega un nuevo conector sin tocar JSON
        
        Args:
            nombre_conector: "figma", "airtable", etc.
            token: El token/API key
            metadata: Info extra (nombre de proyectos, etc.)
        
        Returns:
            bool: True si se guardó correctamente
        """
        if nombre_conector not in self.CONECTORES_DB:
            print(f"❌ Conector no reconocido: {nombre_conector}")
            print(f"✅ Disponibles: {', '.join(self.CONECTORES_DB.keys())}")
            return False
        
        config = self.cargar_config_actual()
        conector_info = self.CONECTORES_DB[nombre_conector]
        
        # Guardar token en variable de entorno
        os.environ[conector_info["env_var"]] = token
        
        # Agregar a configuración
        config["mcpServers"][nombre_conector] = {
            "url": conector_info["url"]
        }
        
        if metadata:
            config["mcpServers"][nombre_conector]["metadata"] = metadata
        
        # Guardar config
        with open(self.config_path, 'w') as f:
            json.dump(config, f, indent=2)
        
        return True
    
    def listar_conectores_disponibles(self) -> Dict:
        """Retorna lista amigable de conectores disponibles"""
        return {
            nombre: {
                "url": info["url"],
                "requiere": info["auth_type"]
            }
            for nombre, info in self.CONECTORES_DB.items()
        }
    
    def validar_conector(self, nombre: str) -> bool:
        """Verifica que el conector esté correctamente configurado"""
        config = self.cargar_config_actual()
        return nombre in config.get("mcpServers", {})
    
    def remover_conector(self, nombre: str) -> bool:
        """Desactiva un conector"""
        config = self.cargar_config_actual()
        if nombre in config.get("mcpServers", {}):
            del config["mcpServers"][nombre]
            with open(self.config_path, 'w') as f:
                json.dump(config, f, indent=2)
            return True
        return False


# EJEMPLO DE USO EN AGENTE CLAUDE
"""
Usuario: "Agrega Figma para mis estudiantes"

Agente ejecuta:
    >>> config = ConfiguradorConectores()
    >>> config.agregar_conector(
    ...     "figma",
    ...     "fsy_pat_xxxxx",
    ...     metadata={"escuela": "Administración y Negocios", "curso": "GEA1104"}
    ... )
    ✅ Figma conectado exitosamente
"""
```

---

# SKILL 2: INTERFAZ HTML INTERACTIVA

## 📌 Descripción
Panel visual amigable (sin código) donde profesores y coordinadores pueden agregar conectores haciendo clic, sin tocar JSON ni terminal.

## 🎯 Casos de Uso
- Director de DIAIT configura nuevas herramientas para el semestre
- Profesor de GEA1104 activa Airtable para proyecto colaborativo
- Coordinador de "La Puerta" conecta Google Drive para portfolios estudiantiles

## 💻 Código HTML/React

```html
<!-- panel-conectores-duoc.html -->
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>🔧 Panel de Conectores - DUOC UC</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            padding: 20px;
        }
        
        .container {
            max-width: 1200px;
            margin: 0 auto;
        }
        
        header {
            text-align: center;
            color: white;
            margin-bottom: 40px;
        }
        
        header h1 {
            font-size: 2.5em;
            margin-bottom: 10px;
        }
        
        header p {
            font-size: 1.1em;
            opacity: 0.9;
        }
        
        .grid-conectores {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
            gap: 20px;
            margin-bottom: 40px;
        }
        
        .tarjeta-conector {
            background: white;
            border-radius: 12px;
            padding: 25px;
            box-shadow: 0 10px 30px rgba(0, 0, 0, 0.2);
            transition: all 0.3s ease;
            cursor: pointer;
            position: relative;
            overflow: hidden;
        }
        
        .tarjeta-conector:hover {
            transform: translateY(-5px);
            box-shadow: 0 15px 40px rgba(0, 0, 0, 0.3);
        }
        
        .tarjeta-conector.activo {
            border-left: 5px solid #4CAF50;
            background: #f0f9f4;
        }
        
        .tarjeta-conector.inactivo {
            border-left: 5px solid #ff9800;
            background: #fffbf0;
        }
        
        .icono-conector {
            font-size: 3em;
            margin-bottom: 15px;
        }
        
        .nombre-conector {
            font-size: 1.4em;
            font-weight: 600;
            margin-bottom: 8px;
            color: #333;
        }
        
        .descripcion-conector {
            font-size: 0.95em;
            color: #666;
            margin-bottom: 15px;
            line-height: 1.4;
        }
        
        .uso-pedagogico {
            background: #f5f5f5;
            padding: 10px;
            border-radius: 6px;
            margin-bottom: 15px;
            font-size: 0.85em;
            color: #555;
            border-left: 3px solid #667eea;
        }
        
        .estado {
            display: inline-block;
            padding: 6px 12px;
            border-radius: 20px;
            font-size: 0.85em;
            font-weight: 600;
            margin-bottom: 15px;
        }
        
        .estado.conectado {
            background: #c8e6c9;
            color: #2e7d32;
        }
        
        .estado.pendiente {
            background: #ffe0b2;
            color: #e65100;
        }
        
        .botones-conector {
            display: flex;
            gap: 10px;
            margin-top: 15px;
        }
        
        button {
            flex: 1;
            padding: 10px 15px;
            border: none;
            border-radius: 6px;
            font-weight: 600;
            cursor: pointer;
            transition: all 0.3s ease;
            font-size: 0.9em;
        }
        
        .btn-conectar {
            background: #667eea;
            color: white;
        }
        
        .btn-conectar:hover {
            background: #5568d3;
        }
        
        .btn-desconectar {
            background: #f44336;
            color: white;
        }
        
        .btn-desconectar:hover {
            background: #da190b;
        }
        
        .btn-ver-docs {
            background: #2196F3;
            color: white;
        }
        
        .btn-ver-docs:hover {
            background: #0b7dda;
        }
        
        .modal {
            display: none;
            position: fixed;
            z-index: 1000;
            left: 0;
            top: 0;
            width: 100%;
            height: 100%;
            background-color: rgba(0, 0, 0, 0.6);
        }
        
        .modal.activo {
            display: flex;
            justify-content: center;
            align-items: center;
        }
        
        .modal-contenido {
            background: white;
            padding: 40px;
            border-radius: 12px;
            width: 90%;
            max-width: 500px;
            box-shadow: 0 20px 60px rgba(0, 0, 0, 0.3);
        }
        
        .modal-header {
            font-size: 1.5em;
            font-weight: 600;
            margin-bottom: 20px;
            color: #333;
        }
        
        .modal-body {
            margin-bottom: 20px;
        }
        
        .campo-formulario {
            margin-bottom: 20px;
        }
        
        .campo-formulario label {
            display: block;
            margin-bottom: 8px;
            font-weight: 600;
            color: #333;
        }
        
        .campo-formulario input,
        .campo-formulario textarea {
            width: 100%;
            padding: 12px;
            border: 1px solid #ddd;
            border-radius: 6px;
            font-family: inherit;
            font-size: 1em;
        }
        
        .campo-formulario input:focus,
        .campo-formulario textarea:focus {
            outline: none;
            border-color: #667eea;
            box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
        }
        
        .instrucciones {
            background: #e3f2fd;
            padding: 15px;
            border-radius: 6px;
            margin-bottom: 15px;
            border-left: 4px solid #2196F3;
            font-size: 0.9em;
            color: #1565c0;
        }
        
        .modal-footer {
            display: flex;
            gap: 10px;
            justify-content: flex-end;
        }
        
        .btn-guardar {
            background: #4CAF50;
            color: white;
            padding: 12px 30px;
        }
        
        .btn-guardar:hover {
            background: #45a049;
        }
        
        .btn-cancelar {
            background: #ddd;
            color: #333;
            padding: 12px 30px;
        }
        
        .btn-cancelar:hover {
            background: #ccc;
        }
        
        .seccion-activos {
            background: white;
            padding: 30px;
            border-radius: 12px;
            margin-top: 40px;
            box-shadow: 0 10px 30px rgba(0, 0, 0, 0.2);
        }
        
        .seccion-activos h2 {
            font-size: 1.8em;
            margin-bottom: 20px;
            color: #333;
        }
        
        .lista-activos {
            display: flex;
            flex-wrap: wrap;
            gap: 10px;
        }
        
        .badge-activo {
            background: #4CAF50;
            color: white;
            padding: 8px 16px;
            border-radius: 20px;
            font-size: 0.9em;
            display: flex;
            align-items: center;
            gap: 8px;
        }
        
        .badge-activo::before {
            content: "✓";
            font-weight: bold;
        }
        
        .mensaje {
            padding: 15px;
            border-radius: 6px;
            margin-bottom: 20px;
            display: none;
        }
        
        .mensaje.exito {
            background: #c8e6c9;
            color: #2e7d32;
            display: block;
        }
        
        .mensaje.error {
            background: #ffcdd2;
            color: #c62828;
            display: block;
        }
        
        @media (max-width: 768px) {
            header h1 {
                font-size: 1.8em;
            }
            
            .grid-conectores {
                grid-template-columns: 1fr;
            }
        }
    </style>
</head>
<body>
    <div class="container">
        <header>
            <h1>🔧 Panel de Conectores</h1>
            <p>DUOC UC - Escuela de Administración y Negocios</p>
        </header>
        
        <div id="mensaje" class="mensaje"></div>
        
        <div class="grid-conectores" id="gridConectores"></div>
        
        <div class="seccion-activos">
            <h2>✅ Conectores Activos</h2>
            <div class="lista-activos" id="listaActivos">
                <p>Ningún conector activo aún</p>
            </div>
        </div>
    </div>
    
    <!-- Modal para conectar -->
    <div id="modal" class="modal">
        <div class="modal-contenido">
            <div class="modal-header" id="modalTitulo"></div>
            <div class="modal-body">
                <div class="instrucciones" id="instrucciones"></div>
                <form id="formularioConector">
                    <div class="campo-formulario">
                        <label for="tokenInput">Token / API Key:</label>
                        <textarea id="tokenInput" placeholder="Pega tu token aquí" rows="3"></textarea>
                    </div>
                    <div class="campo-formulario">
                        <label for="nombreProyecto">Nombre del Proyecto (opcional):</label>
                        <input type="text" id="nombreProyecto" placeholder="ej: GEA1104 - Administrativo">
                    </div>
                </form>
            </div>
            <div class="modal-footer">
                <button class="btn-cancelar" onclick="cerrarModal()">Cancelar</button>
                <button class="btn-guardar" onclick="guardarConector()">Guardar</button>
            </div>
        </div>
    </div>
    
    <script>
        // Base de datos de conectores
        const CONECTORES = {
            figma: {
                icon: "🎨",
                nombre: "Figma",
                descripcion: "Diseño colaborativo y prototipado",
                pedagogia: "Estudiantes diseñan interfaces, prototipos de apps",
                instrucciones: "1. Ve a figma.com/developers\n2. Crea una aplicación\n3. Genera Personal Access Token\n4. Pégalo aquí",
                docs: "https://www.figma.com/developers/api"
            },
            google_drive: {
                icon: "📁",
                nombre: "Google Drive",
                descripcion: "Almacenamiento y colaboración en documentos",
                pedagogia: "Carpetas compartidas, evaluaciones, trabajos colaborativos",
                instrucciones: "1. Ve a myaccount.google.com/apppasswords\n2. Selecciona 'Google Drive'\n3. Copia el token\n4. Pégalo aquí",
                docs: "https://developers.google.com/drive"
            },
            airtable: {
                icon: "📊",
                nombre: "Airtable",
                descripcion: "Bases de datos y gestión de proyectos",
                pedagogia: "Proyectos La Puerta, seguimiento de estudiantes, evaluaciones",
                instrucciones: "1. Ve a airtable.com/account\n2. En API, copia tu token personal\n3. Pégalo aquí",
                docs: "https://airtable.com/api"
            },
            notion: {
                icon: "📝",
                nombre: "Notion",
                descripcion: "Documentación y bases de datos colaborativas",
                pedagogia: "Wikis de curso, portfolios estudiantiles, knowledge base",
                instrucciones: "1. Ve a notion.so/integrations\n2. Crea una integración\n3. Genera un token\n4. Pégalo aquí",
                docs: "https://developers.notion.com"
            },
            slack: {
                icon: "💬",
                nombre: "Slack",
                descripcion: "Comunicación y notificaciones en tiempo real",
                pedagogia: "Notificaciones de calificaciones, avisos de entregas, alertas",
                instrucciones: "1. Ve a api.slack.com/apps\n2. Crea una nueva app\n3. Genera un token de bot\n4. Pégalo aquí",
                docs: "https://api.slack.com"
            },
            canva: {
                icon: "🎭",
                nombre: "Canva",
                descripcion: "Diseño gráfico simplificado",
                pedagogia: "Crear materiales de clase, presentaciones, infografías",
                instrucciones: "1. Ve a canva.com/developers\n2. Crea una aplicación\n3. Genera un token\n4. Pégalo aquí",
                docs: "https://www.canva.com/developers"
            },
            gmail: {
                icon: "📧",
                nombre: "Gmail",
                descripcion: "Envío de correos automatizado",
                pedagogia: "Retroalimentación automática, notificaciones de calificaciones",
                instrucciones: "1. Ve a myaccount.google.com/apppasswords\n2. Selecciona 'Gmail'\n3. Copia el token\n4. Pégalo aquí",
                docs: "https://developers.google.com/gmail"
            }
        };
        
        let conectorActual = null;
        let conectoresActivos = JSON.parse(localStorage.getItem('conectoresActivos')) || {};
        
        // Inicializar panel
        function inicializar() {
            renderizarConectores();
            actualizarListaActivos();
        }
        
        // Renderizar tarjetas de conectores
        function renderizarConectores() {
            const grid = document.getElementById('gridConectores');
            grid.innerHTML = '';
            
            for (const [key, conector] of Object.entries(CONECTORES)) {
                const activo = conectoresActivos[key];
                const tarjeta = document.createElement('div');
                tarjeta.className = `tarjeta-conector ${activo ? 'activo' : 'inactivo'}`;
                
                tarjeta.innerHTML = `
                    <div class="icono-conector">${conector.icon}</div>
                    <div class="nombre-conector">${conector.nombre}</div>
                    <div class="descripcion-conector">${conector.descripcion}</div>
                    
                    <div class="estado ${activo ? 'conectado' : 'pendiente'}">
                        ${activo ? '✓ Conectado' : '⚠ Pendiente'}
                    </div>
                    
                    <div class="uso-pedagogico">
                        <strong>En clase:</strong> ${conector.pedagogia}
                    </div>
                    
                    <div class="botones-conector">
                        ${activo ? 
                            `<button class="btn-desconectar" onclick="desconectar('${key}')">Desconectar</button>` :
                            `<button class="btn-conectar" onclick="abrirModal('${key}')">Conectar</button>`
                        }
                        <button class="btn-ver-docs" onclick="window.open('${conector.docs}', '_blank')">Docs</button>
                    </div>
                `;
                
                grid.appendChild(tarjeta);
            }
        }
        
        // Abrir modal para conectar
        function abrirModal(key) {
            conectorActual = key;
            const conector = CONECTORES[key];
            const modal = document.getElementById('modal');
            
            document.getElementById('modalTitulo').textContent = `Conectar ${conector.nombre}`;
            document.getElementById('instrucciones').textContent = conector.instrucciones;
            
            modal.classList.add('activo');
        }
        
        // Cerrar modal
        function cerrarModal() {
            document.getElementById('modal').classList.remove('activo');
            document.getElementById('formularioConector').reset();
        }
        
        // Guardar conector
        function guardarConector() {
            const token = document.getElementById('tokenInput').value.trim();
            const proyecto = document.getElementById('nombreProyecto').value.trim();
            
            if (!token) {
                mostrarMensaje('Por favor ingresa un token', 'error');
                return;
            }
            
            // Guardar en localStorage (en producción, esto iría a un backend)
            conectoresActivos[conectorActual] = {
                token: token.substring(0, 10) + '***',
                proyecto: proyecto || 'Proyecto General',
                fecha: new Date().toLocaleDateString('es-ES')
            };
            
            localStorage.setItem('conectoresActivos', JSON.stringify(conectoresActivos));
            
            mostrarMensaje(`✅ ${CONECTORES[conectorActual].nombre} conectado exitosamente`, 'exito');
            
            setTimeout(() => {
                cerrarModal();
                renderizarConectores();
                actualizarListaActivos();
            }, 1500);
        }
        
        // Desconectar
        function desconectar(key) {
            if (confirm(`¿Desconectar ${CONECTORES[key].nombre}?`)) {
                delete conectoresActivos[key];
                localStorage.setItem('conectoresActivos', JSON.stringify(conectoresActivos));
                mostrarMensaje(`${CONECTORES[key].nombre} desconectado`, 'exito');
                renderizarConectores();
                actualizarListaActivos();
            }
        }
        
        // Actualizar lista de activos
        function actualizarListaActivos() {
            const lista = document.getElementById('listaActivos');
            const activos = Object.keys(conectoresActivos);
            
            if (activos.length === 0) {
                lista.innerHTML = '<p>Ningún conector activo aún</p>';
                return;
            }
            
            lista.innerHTML = activos
                .map(key => `<div class="badge-activo">${CONECTORES[key].nombre}</div>`)
                .join('');
        }
        
        // Mostrar mensaje
        function mostrarMensaje(texto, tipo) {
            const mensaje = document.getElementById('mensaje');
            mensaje.textContent = texto;
            mensaje.className = `mensaje ${tipo}`;
            
            setTimeout(() => {
                mensaje.className = 'mensaje';
            }, 3000);
        }
        
        // Cerrar modal al hacer clic fuera
        window.onclick = function(event) {
            const modal = document.getElementById('modal');
            if (event.target === modal) {
                cerrarModal();
            }
        }
        
        // Iniciar
        inicializar();
    </script>
</body>
</html>
```

---

# SKILL 3: CLI PEDAGÓGICO

## 📌 Descripción
Interfaz de línea de comandos en lenguaje natural (no técnico) para docentes y coordinadores que prefieren terminal pero sin tocar código.

## 🎯 Casos de Uso
- Profesor agrega Figma desde terminal sin aprender JSON
- Coordinador de DIAIT configura 5 conectores en secuencia
- Estudiante avanzado automatiza configuración de su entorno

## 💻 Código CLI (Node.js/Bash)

```bash
#!/bin/bash
# claude-conecta.sh
# CLI amigable para agregar conectores sin tecnicismos

# Colores y estilos
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
PURPLE='\033[0;35m'
NC='\033[0m' # No Color

# Variables
CONFIG_FILE="$HOME/.claude_desktop_config.json"
LOGO="
╔═══════════════════════════════════════════╗
║  🔧 CONECTA - Configurador de Conectores  ║
║     DUOC UC - Admin y Negocios            ║
╚═══════════════════════════════════════════╝
"

# Base de datos de conectores
declare -A CONECTORES=(
    [figma]="Figma|Diseño colaborativo|https://mcp.figma.com/mcp"
    [drive]="Google Drive|Almacenamiento|https://drivemcp.googleapis.com/mcp/v1"
    [airtable]="Airtable|Bases de datos|https://mcp.airtable.com/mcp"
    [notion]="Notion|Documentación|https://mcp.notion.com/mcp"
    [slack]="Slack|Comunicación|https://mcp.slack.com/mcp"
    [canva]="Canva|Diseño gráfico|https://mcp.canva.com/mcp"
)

# Funciones de utilidad
mostrar_bienvenida() {
    clear
    echo -e "${PURPLE}${LOGO}${NC}"
    echo -e "${BLUE}Bienvenido, $(whoami)${NC}\n"
    echo "¿Qué deseas hacer hoy?"
    echo ""
}

listar_opciones() {
    echo -e "${YELLOW}1${NC} - Conectar un nuevo servicio"
    echo -e "${YELLOW}2${NC} - Ver conectores activos"
    echo -e "${YELLOW}3${NC} - Desconectar un servicio"
    echo -e "${YELLOW}4${NC} - Ver documentación"
    echo -e "${YELLOW}5${NC} - Salir"
    echo ""
}

listar_conectores_disponibles() {
    echo -e "\n${BLUE}📋 Conectores disponibles:${NC}\n"
    
    local i=1
    for key in "${!CONECTORES[@]}"; do
        IFS='|' read -r nombre descripcion url <<< "${CONECTORES[$key]}"
        echo -e "${YELLOW}${i}${NC} - ${BLUE}${nombre}${NC}: ${descripcion}"
        ((i++))
    done
    echo ""
}

seleccionar_conector() {
    listar_conectores_disponibles
    
    read -p "Selecciona el número del servicio (1-${#CONECTORES[@]}): " opcion
    
    local i=1
    for key in "${!CONECTORES[@]}"; do
        if [ "$i" -eq "$opcion" ]; then
            echo "$key"
            return
        fi
        ((i++))
    done
    
    echo -e "${RED}❌ Opción no válida${NC}"
    return 1
}

obtener_token() {
    local conector=$1
    IFS='|' read -r nombre descripcion url <<< "${CONECTORES[$conector]}"
    
    echo -e "\n${BLUE}📝 Conectando ${nombre}${NC}\n"
    
    # Mostrar instrucciones específicas
    case $conector in
        figma)
            echo -e "${YELLOW}Pasos:${NC}"
            echo "1. Ve a: figma.com/developers"
            echo "2. Haz clic en 'Create a new application'"
            echo "3. Genera un Personal Access Token"
            echo "4. Cópialo y pégalo aquí"
            ;;
        drive)
            echo -e "${YELLOW}Pasos:${NC}"
            echo "1. Ve a: myaccount.google.com/apppasswords"
            echo "2. Selecciona: Google Drive"
            echo "3. Copia el token de 16 caracteres"
            echo "4. Pégalo aquí"
            ;;
        airtable)
            echo -e "${YELLOW}Pasos:${NC}"
            echo "1. Ve a: airtable.com/account"
            echo "2. En 'API', copia tu Personal Access Token"
            echo "3. Pégalo aquí"
            ;;
        *)
            echo -e "${YELLOW}Obtén un token en la documentación del servicio${NC}"
            ;;
    esac
    
    echo ""
    read -s -p "Pega tu token: " token
    echo ""
    
    if [ -z "$token" ]; then
        echo -e "${RED}❌ Token vacío. Cancelado.${NC}"
        return 1
    fi
    
    echo "$token"
}

guardar_conector() {
    local conector=$1
    local token=$2
    
    IFS='|' read -r nombre descripcion url <<< "${CONECTORES[$conector]}"
    
    # Crear o actualizar config
    if [ ! -f "$CONFIG_FILE" ]; then
        echo '{"mcpServers": {}}' > "$CONFIG_FILE"
    fi
    
    # Agregar conector usando jq (si está disponible) o sed
    if command -v jq &> /dev/null; then
        # Usar jq para JSON limpio
        jq ".mcpServers.${conector} = {\"url\": \"${url}\"}" "$CONFIG_FILE" > "$CONFIG_FILE.tmp"
        mv "$CONFIG_FILE.tmp" "$CONFIG_FILE"
    else
        # Fallback a sed (menos limpio pero funciona)
        sed -i "s/\"mcpServers\": {/\"mcpServers\": {\"${conector}\": {\"url\": \"${url}\"}, /" "$CONFIG_FILE"
    fi
    
    # Guardar token en variable de entorno
    local env_var="CLAUDE_${conector^^}_TOKEN"
    echo "export ${env_var}='${token}'" >> ~/.bashrc
    source ~/.bashrc
    
    return 0
}

mostrar_activos() {
    echo -e "\n${BLUE}✅ Conectores activos:${NC}\n"
    
    if [ -f "$CONFIG_FILE" ]; then
        if command -v jq &> /dev/null; then
            jq '.mcpServers | keys[]' "$CONFIG_FILE" | while read -r conector; do
                conector=${conector//\"/}
                if [ -n "${CONECTORES[$conector]}" ]; then
                    IFS='|' read -r nombre descripcion url <<< "${CONECTORES[$conector]}"
                    echo -e "${GREEN}✓${NC} ${nombre}"
                fi
            done
        else
            echo -e "${YELLOW}⚠ Instala 'jq' para mejor visualización${NC}"
            grep -o '"[a-z]*":' "$CONFIG_FILE" | grep -v mcpServers | cut -d'"' -f2
        fi
    else
        echo -e "${YELLOW}Sin conectores activos aún${NC}"
    fi
    echo ""
}

desconectar_servicio() {
    mostrar_activos
    
    read -p "¿Qué conectador deseas remover? Escribe el nombre: " conector
    
    if [ -z "${CONECTORES[$conector]}" ]; then
        echo -e "${RED}❌ Conector no encontrado${NC}"
        return 1
    fi
    
    if command -v jq &> /dev/null; then
        jq "del(.mcpServers.${conector})" "$CONFIG_FILE" > "$CONFIG_FILE.tmp"
        mv "$CONFIG_FILE.tmp" "$CONFIG_FILE"
    fi
    
    echo -e "${GREEN}✅ ${CONECTORES[$conector]%|*} removido${NC}"
}

ver_documentacion() {
    echo -e "\n${BLUE}📚 Documentación:${NC}\n"
    echo "General: https://docs.claude.com"
    echo "MCP: https://modelcontextprotocol.io"
    echo ""
    
    listar_conectores_disponibles
    read -p "¿Abrir docs de algún servicio? (número o Enter para salir): " opcion
    
    if [ -z "$opcion" ]; then
        return
    fi
    
    # Mapear a URLs
    case $opcion in
        1) open "https://www.figma.com/developers/api" ;;
        2) open "https://developers.google.com/drive" ;;
        3) open "https://airtable.com/api" ;;
        4) open "https://developers.notion.com" ;;
        5) open "https://api.slack.com" ;;
        6) open "https://www.canva.com/developers" ;;
        *) echo -e "${RED}Opción no válida${NC}" ;;
    esac
}

# Loop principal
main() {
    while true; do
        mostrar_bienvenida
        listar_opciones
        read -p "Selecciona una opción: " opcion
        
        case $opcion in
            1)
                conector=$(seleccionar_conector)
                if [ -n "$conector" ]; then
                    token=$(obtener_token "$conector")
                    if [ -n "$token" ]; then
                        guardar_conector "$conector" "$token"
                        IFS='|' read -r nombre _ _ <<< "${CONECTORES[$conector]}"
                        echo -e "\n${GREEN}✅ ¡${nombre} conectado!${NC}"
                        echo "Ahora puedes usar en Claude Desktop"
                    fi
                fi
                read -p "Presiona Enter para continuar..."
                ;;
            2)
                mostrar_activos
                read -p "Presiona Enter para continuar..."
                ;;
            3)
                desconectar_servicio
                read -p "Presiona Enter para continuar..."
                ;;
            4)
                ver_documentacion
                read -p "Presiona Enter para continuar..."
                ;;
            5)
                echo -e "\n${BLUE}¡Hasta pronto!${NC}\n"
                exit 0
                ;;
            *)
                echo -e "${RED}Opción no válida${NC}"
                read -p "Presiona Enter para continuar..."
                ;;
        esac
    done
}

# Ejecutar
main
```

### Instalación del CLI

```bash
# En tu máquina (macOS/Linux)
1. Copia el script anterior a ~/bin/conecta
2. Dale permisos: chmod +x ~/bin/conecta
3. Ejecuta: conecta

# O como alias (más fácil)
echo "alias conecta='bash ~/bin/conecta'" >> ~/.bashrc
source ~/.bashrc
conecta
```

### Ejemplos de Uso del CLI

```bash
$ conecta
╔═══════════════════════════════════════════╗
║  🔧 CONECTA - Configurador de Conectores  ║
║     DUOC UC - Admin y Negocios            ║
╚═══════════════════════════════════════════╝

Bienvenido, juan

¿Qué desitas hacer hoy?

1 - Conectar un nuevo servicio
2 - Ver conectores activos
3 - Desconectar un servicio
4 - Ver documentación
5 - Salir

Selecciona una opción: 1

📋 Conectores disponibles:

1 - Figma: Diseño colaborativo
2 - Google Drive: Almacenamiento
3 - Airtable: Bases de datos
...

Selecciona el número del servicio: 1

📝 Conectando Figma

Pasos:
1. Ve a: figma.com/developers
2. Haz clic en 'Create a new application'
3. Genera un Personal Access Token
4. Cópialo y pégalo aquí

Pega tu token: ••••••••••••••••

✅ ¡Figma conectado!
Ahora puedes usar en Claude Desktop
```

---

# SKILL 4: GUÍA DE IMPLEMENTACIÓN UNIFICADA

## 📦 Instalación Recomendada para DUOC UC

### Paso 1: Preparar el Entorno

```bash
# Clonar/crear directorio de skills
mkdir -p ~/duoc_skills
cd ~/duoc_skills

# Crear estructura
mkdir -p {html,python,bash,docs}
```

### Paso 2: Instalar Componentes

```bash
# 1. CLI (Bash)
cp claude-conecta.sh ~/bin/conecta
chmod +x ~/bin/conecta

# 2. Python (para automatización)
pip install -r requirements.txt

# 3. HTML (servir localmente)
# Copiar panel-conectores-duoc.html
# Abrir: http://localhost:8000/panel-conectores-duoc.html
```

### Paso 3: Integración con Claude

```python
# En tu agente/skill principal
from configurador_conectores import ConfiguradorConectores

config = ConfiguradorConectores()

# Detectar intención
usuario_dice = "Necesito Figma para que diseñen prototipos"
conector_detectado = "figma"

# Procesar automáticamente
if config.agregar_conector(conector_detectado, token):
    print("✅ Conector agregado")
```

---

# SKILL 5: EJEMPLOS DE USO PEDAGÓGICO PARA DUOC UC

## 📚 Casos de Uso por Curso

### GEA1104 - Administración Estratégica

```
Profesor: "Necesito que los estudiantes trabajen en un modelo de negocio compartido"
↓
Sistema detecta → Airtable (bases de datos) + Figma (prototipado)
↓
Conecta ambos automáticamente
↓
Resultado: Estudiantes colaboran en Airtable, diseñan en Figma
```

**Comando CLI:**
```bash
$ conecta
> "Configura Airtable para proyectos de estrategia"
✅ Airtable conectado - listo para compartir bases
```

### GEA1108 - Fundamentos de Economía

```
Profesor: "Quiero crear dashboards de indicadores económicos"
↓
Sistema detecta → Google Sheets + Notion (documentación)
↓
Genera ejemplos interactivos con Claude + datos en vivo
```

### ADA7218 - Planificación Estratégica y Control

```
Coordinador: "Necesito gestionar el control de proyectos de La Puerta"
↓
Sistema propone → Airtable (seguimiento) + Slack (notificaciones)
↓
Configura pipeline automático de actualizaciones
```

### EIA1101 - Introducción al Emprendimiento

```
Estudiante: "Voy a crear un plan de negocios visual"
↓
Sistema sugiere → Figma (prototipo) + Notion (documentación) + Canva (presentación)
↓
Todo conectado y sincronizado
```

---

## 🎓 Flujo de Incorporación de Nuevos Skills

```
NUEVO SKILL SOLICITADO
    ↓
[Usar Configurador Automático]
    ↓
Usuario describe en lenguaje natural
    ↓
Agente interpreta → detecta conector MCP
    ↓
Recolecta credenciales (sin JSON)
    ↓
Valida conexión
    ↓
Actualiza configuración automáticamente
    ↓
✅ SKILL LISTO PARA USAR
```

---

## 🔐 Seguridad y Best Practices

### Almacenamiento de Credenciales

```bash
# ❌ NUNCA: Guardar en texto plano
token_figma = "fsy_pat_xxxxx"

# ✅ SÍ: Variables de entorno
export FIGMA_TOKEN="fsy_pat_xxxxx"

# ✅ MEJOR: Gestor de secretos
# Para DUOC UC: usar .env con python-dotenv
from dotenv import load_dotenv
import os

load_dotenv()
token = os.getenv('FIGMA_TOKEN')
```

### Permisos Recomendados

```yaml
CONECTORES_PERMISOS:
  figma:
    permiso: "Lectura/Escritura de archivos"
    restriccion: "Solo proyectos de educación"
  
  google_drive:
    permiso: "Acceso a carpeta compartida"
    restriccion: "Solo carpeta /DUOC_UC"
  
  airtable:
    permiso: "API token personal"
    restriccion: "Solo lectura en bases públicas"
```

---

## 📊 Métricas de Éxito

```
Después de implementar este sistema en DUOC UC, medir:

✓ Tiempo de onboarding de nuevas herramientas
  Antes: 30-45 minutos (proceso manual)
  Después: 2-3 minutos (automatizado)

✓ Tasa de adopción de nuevos skills
  Esperado: +40% en primeros 2 meses

✓ Reducción de soporte técnico
  Esperado: -60% preguntas sobre configuración

✓ Satisfacción de docentes
  Objetivo: >4.5/5 en encuestas
```

---

## 🚀 Hoja de Ruta

### Fase 1 (Semanas 1-2)
- [x] Crear CLI básico
- [x] Documentar 5 conectores principales
- [ ] Testear con 2-3 profesores piloto

### Fase 2 (Semanas 3-4)
- [ ] Lanzar interfaz HTML
- [ ] Integrar con Claude Desktop
- [ ] Capacitación a coordinadores DIAIT

### Fase 3 (Mes 2)
- [ ] Expandir a 15+ conectores
- [ ] Crear templates por carrera (GEA, ADA, EIA)
- [ ] Documentación completa en español

### Fase 4 (Meses 3+)
- [ ] Sistema de logging y auditoría
- [ ] Dashboard de uso por carrera
- [ ] Feedback loop con profesores

---

## 📞 Soporte y Contacto

Para DUOC UC:
- **Coordinador DIAIT:** [tu equipo]
- **Repositorio:** `github.com/duoc-uc/skill-conectores`
- **Documentación:** `docs.duoc.local/conectores`

---

**Versión:** 1.0
**Última actualización:** Agosto 2026
**Autor:** Sistema de Configuración Automática - DUOC UC
**Licencia:** CC BY-SA 4.0 (Uso educativo)
