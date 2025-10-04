import os
import requests
from commands.files import FileCommands
from commands.search import SearchCommands
from commands.system import SystemCommands
from commands.network import NetworkCommands
from commands.processes import ProcessCommands
from commands.utils import UtilCommands
from command_map.command_map import build_command_map


class LinuxToWindowsTranslator:
    def __init__(self):
        # Instancia las clases de comandos
        self.file_cmds = FileCommands()
        self.search_cmds = SearchCommands()
        self.system_cmds = SystemCommands()
        self.network_cmds = NetworkCommands()
        self.process_cmds = ProcessCommands()
        self.util_cmds = UtilCommands()

        # Mapa de traducción
        self.command_map = build_command_map(
            self.file_cmds,
            self.search_cmds,
            self.system_cmds,
            self.network_cmds,
            self.process_cmds,
            self.util_cmds
        )

    def translate(self, command_line):
        parts = command_line.strip().split()
        if not parts:
            return None
        base_command = parts[0]
        args = parts[1:]
        if base_command in self.command_map:
            return self.command_map[base_command](args)
        return command_line

    def suggest(self, partial_command):
        """Sugerencias IA con Gemini 2.0 Flash"""
        # ⚙️ Usa variable de entorno o clave embebida (seguro si es local)
        api_key = os.getenv("GOOGLE_API_KEY", "AIzaSyBW6snQqL-4ZjWlHjkteC5GEgK5wOHSVAk")

        if not api_key:
            print("⚠️ Falta GOOGLE_API_KEY. Configúrala con:")
            print("   setx GOOGLE_API_KEY \"tu_api_key_aquí\"")
            return []

        prompt = f"""
        Estoy escribiendo comandos en una terminal Linux simulada en Windows.
        Sugiere cómo completar el siguiente comando:
        \"{partial_command}\"
        Devuelve solo 3 sugerencias posibles, breves y útiles, una por línea.
        """

        try:
            url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent?key={api_key}"
            payload = { "contents": [ { "parts": [ { "text": prompt } ] } ] }

            response = requests.post(url, json=payload, timeout=10)
            response.raise_for_status()
            data = response.json()

            text = (
                data.get("candidates", [{}])[0]
                .get("content", {})
                .get("parts", [{}])[0]
                .get("text", "")
            )

            # Procesar líneas útiles
            suggestions = [
                line.strip("•-→ ").strip()
                for line in text.split("\n")
                if line.strip()
            ][:3]

            return suggestions

        except Exception as e:
            print(f"❌ Error en autocompletado IA: {e}")
            return []
