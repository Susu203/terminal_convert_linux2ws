import subprocess
import sys

class CommandExecutor:
    """Ejecuta comandos de PowerShell en Windows."""

    def execute(self, powershell_command):
        """Ejecuta el comando de PowerShell traducido o sin traducir"""
        try:
            process = subprocess.Popen(
                ['powershell', '-Command', powershell_command],
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True,
                shell=True
            )

            # Mostrar salida en tiempo real
            while True:
                output = process.stdout.readline()
                if output:
                    print(output, end='')
                elif process.poll() is not None:
                    break

            # Mostrar errores si hay
            err = process.stderr.read()
            if err:
                print(err, file=sys.stderr)

            return process.returncode
        except Exception as e:
            print(f"Error ejecutando comando: {e}", file=sys.stderr)
            return 1
