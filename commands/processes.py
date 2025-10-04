class ProcessCommands:
    """Traduce comandos de procesos comunes a PowerShell ejecutables."""
    
    def _translate_ps(self, args):
        """ps - listar procesos"""
        if 'aux' in ''.join(args):
            return "Get-Process | Format-Table -AutoSize"
        return "Get-Process"
    
    def _translate_top(self, args):
        """top - monitor de procesos"""
        return "Get-Process | Sort-Object CPU -Descending | Select-Object -First 10 | Format-Table -AutoSize"
    
    def _translate_htop(self, args):
        """htop - monitor interactivo"""
        return "Start-Process taskmgr"
    
    def _translate_kill(self, args):
        """kill - terminar proceso"""
        if args:
            pid = args[-1].lstrip('-')
            return f"Stop-Process -Id {pid} -Force"
        return "Write-Host '❌ kill: falta el PID'"
    
    def _translate_killall(self, args):
        """killall - terminar procesos por nombre"""
        if args:
            return f"Stop-Process -Name '{args[0]}' -Force"
        return "Write-Host '❌ killall: falta el nombre del proceso'"
    
    def _translate_jobs(self, args):
        """jobs - trabajos en segundo plano"""
        return "Get-Job"
    
    def _translate_bg(self, args):
        """bg - enviar a segundo plano"""
        return "Write-Host 'ℹ️ bg: usa Start-Job para ejecutar en segundo plano'"
    
    def _translate_fg(self, args):
        """fg - traer a primer plano"""
        return "Write-Host 'ℹ️ fg: usa Receive-Job para traer el trabajo al primer plano'"
