class SystemCommands:
    """Comandos de sistema y administración."""

# ========== 🧠 INFORMACIÓN DEL SISTEMA ==========    
    def _translate_uname(self, args):
        """uname - información del sistema"""
        if '-a' in args:
            return "systeminfo"
        return "Get-ComputerInfo | Select-Object CsName, OsName, OsVersion"
    
    def _translate_hostname(self, args):
        """hostname - nombre del equipo"""
        return "hostname"
    
    def _translate_uptime(self, args):
        """uptime - tiempo encendido"""
        return "(Get-Date) - (gcim Win32_OperatingSystem).LastBootUpTime"
    
    def _translate_whoami(self, args):
        """whoami - usuario actual"""
        return "whoami"
    
    def _translate_who(self, args):
        """who - usuarios conectados"""
        return "query user"
    
    def _translate_id(self, args):
        """id - info de usuario"""
        return "whoami /all"
    
    def _translate_date(self, args):
        """date - fecha y hora"""
        return "Get-Date"
    
    def _translate_cal(self, args):
        """cal - calendario"""
        return "Get-Date | Select-Object Month, Year"
    
    def _translate_env(self, args):
        """env - variables de entorno"""
        return "Get-ChildItem Env:"
    
    def _translate_set(self, args):
        """set - mostrar/establecer variables"""
        if args:
            return f"$env:{args[0]}"
        return "Get-ChildItem Env:"
    
# ========== 🧩 ALIAS Y SHELL ==========
    
    def _translate_alias(self, args):
        """alias - crear alias"""
        if args:
            return f"Set-Alias {args[0]}"
        return "Get-Alias"
    
    def _translate_unalias(self, args):
        """unalias - eliminar alias"""
        if args:
            return f"Remove-Item Alias:{args[0]}"
        return "Remove-Item Alias:"
    
    def _translate_history(self, args):
        """history - historial de comandos"""
        return "Get-History"
    
    def _translate_clear(self, args):
        """clear - limpiar pantalla"""
        return "Clear-Host"
    
    def _translate_exit(self, args):
        """exit - salir"""
        return "exit"
    
    def _translate_source(self, args):
        """source - ejecutar script"""
        if args:
            return f". .\\{args[0]}"
        return ". .\\script.ps1"

# ========== 🧰 ADMINISTRACIÓN / ROOT ==========
    
    def _translate_sudo(self, args):
        """sudo - ejecutar como administrador"""
        if args:
            cmd = ' '.join(args)
            return f"Start-Process powershell -Verb RunAs -ArgumentList '-Command {cmd}'"
        return "# SUDO: ejecutar PowerShell como Administrador"
    
    def _translate_su(self, args):
        """su - cambiar usuario"""
        return "# SU: usar runas /user:usuario cmd"
    
    def _translate_apt_get(self, args):
        """apt-get - gestor de paquetes"""
        return "# APT-GET: usar winget, choco o scoop en Windows"
    
    def _translate_apt(self, args):
        """apt - gestor de paquetes"""
        return "# APT: usar winget install paquete"
    
    def _translate_yum(self, args):
        """yum - gestor de paquetes"""
        return "# YUM: usar winget en Windows"
    
    def _translate_dnf(self, args):
        """dnf - gestor de paquetes"""
        return "# DNF: usar winget en Windows"
    
    def _translate_pacman(self, args):
        """pacman - gestor de paquetes"""
        return "# PACMAN: usar winget en Windows"

# ========== 🧹 LIMPIEZA Y MANTENIMIENTO ==========
    
    def _translate_sync(self, args):
        """sync - sincronizar sistema de archivos"""
        return "# SYNC: no necesario en Windows (se hace automáticamente)"
    
    def _translate_shutdown(self, args):
        """shutdown - apagar sistema"""
        if '-h' in args or 'now' in args:
            return "shutdown /s /t 0"
        return "shutdown /s /t 60"
    
    def _translate_reboot(self, args):
        """reboot - reiniciar sistema"""
        return "shutdown /r /t 0"
    
    def _translate_sleep(self, args):
        """sleep - pausar ejecución"""
        if args:
            return f"Start-Sleep -Seconds {args[0]}"
        return "Start-Sleep"
    
    def _translate_timeout(self, args):
        """timeout - esperar tiempo"""
        if args:
            return f"timeout /t {args[0]}"
        return "timeout /t 10"
    
    def _translate_cron(self, args):
        """cron - tareas programadas"""
        return "# CRON: usar Task Scheduler (schtasks)"
    
    def _translate_crontab(self, args):
        """crontab - editar tareas programadas"""
        return "schtasks /query"
