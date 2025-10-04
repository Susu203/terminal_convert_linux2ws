import os
import sys
from translator import LinuxToWindowsTranslator
from executor import CommandExecutor

def main():
    translator = LinuxToWindowsTranslator()
    executor = CommandExecutor()

    print("╔═══════════════════════════════════════════════════════╗")
    print("║   🐧➡️💻  Linux to Windows Command Translator       ║")
    print("╚═══════════════════════════════════════════════════════╝")
    print("📚 +90 comandos Linux traducidos a PowerShell")
    print("💡 Escribe 'exit' o 'quit' para salir")
    print("💡 Añade '?' al final de un comando para obtener sugerencias con IA\n")

    while True:
        try:
            # Prompt dinámico
            current_dir = os.getcwd()
            user = os.environ.get('USERNAME', 'user')
            prompt = f"\033[92m{user}@windows\033[0m:\033[94m{current_dir}\033[0m$ "

            command = input(prompt).strip()

            # Salida
            if command.lower() in ['exit', 'quit']:
                print("👋 ¡Hasta luego!")
                break

            if not command:
                continue

            parts = command.split()

            # cd
            if parts[0] == 'cd':
                try:
                    if len(parts) == 1:
                        os.chdir(os.path.expanduser('~'))
                    else:
                        os.chdir(' '.join(parts[1:]))
                except Exception as e:
                    print(f"cd: {e}", file=sys.stderr)
                continue

            # clear
            if parts[0] == 'clear':
                os.system('cls' if os.name == 'nt' else 'clear')
                continue

            # 🔮 Autocompletado IA
            if command.endswith('?'):
                query = command[:-1].strip()
                suggestions = translator.suggest(query)
                if suggestions:
                    print("\n🔮 Sugerencias IA:")
                    for s in suggestions:
                        print(f"  → {s}")
                else:
                    print("⚠️ No se pudieron generar sugerencias.")
                continue

            # Traducción y ejecución
            powershell_cmd = translator.translate(command)
            if powershell_cmd and powershell_cmd != command:
                print(f"\033[93m[PowerShell]\033[0m {powershell_cmd}")
                executor.execute(powershell_cmd)
            else:
                print(f"\033[90m[Raw]\033[0m {command}")
                executor.execute(command)

        except KeyboardInterrupt:
            print("\n👋 ¡Hasta luego!")
            break
        except Exception as e:
            print(f"❌ Error: {e}", file=sys.stderr)

if __name__ == "__main__":
    main()
