class UtilCommands:
    """Traduce utilidades varias a PowerShell."""
    
    # ========== 🧭 UTILIDADES VARIAS ==========
    
    def _translate_which(self, args):
        """which - localizar comando"""
        if args:
            return f"Get-Command {args[0]} | Select-Object Source"
        return "Get-Command"
    
    def _translate_man(self, args):
        """man - manual de comandos"""
        if args:
            return f"Get-Help {args[0]} -Full"
        return "Get-Help"
    
    def _translate_basename(self, args):
        """basename - nombre base de ruta"""
        if args:
            return f"Split-Path {args[0]} -Leaf"
        return "Split-Path -Leaf"
    
    def _translate_dirname(self, args):
        """dirname - directorio de ruta"""
        if args:
            return f"Split-Path {args[0]} -Parent"
        return "Split-Path -Parent"
    
    def _translate_xargs(self, args):
        """xargs - construir comandos desde entrada"""
        return "# XARGS: usar ForEach-Object en PowerShell"
    
    def _translate_yes(self, args):
        """yes - responder automáticamente"""
        text = args[0] if args else "y"
        return f"while($true) {{ Write-Output '{text}' }}"
    
    def _translate_printf(self, args):
        """printf - formato de salida"""
        if args:
            return f"Write-Output {' '.join(args)}"
        return "Write-Output"
    
    def _translate_expr(self, args):
        """expr - evaluar expresión"""
        if args:
            return f"[Math]::Evaluate('{' '.join(args)}')"
        return "[Math]::Evaluate"