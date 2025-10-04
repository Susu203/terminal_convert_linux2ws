class SearchCommands:
    """Traduce comandos de búsqueda y filtrado a PowerShell."""
    
    # ========== 🔍 BÚSQUEDA Y FILTRADO ==========
    
    def _translate_grep(self, args):
        """grep - buscar texto en archivos"""
        if args:
            pattern = args[0]
            files = args[1:] if len(args) > 1 else []
            if files:
                return f"Select-String -Pattern '{pattern}' -Path {' '.join(files)}"
            else:
                return f"Select-String -Pattern '{pattern}'"
        return "Select-String"
    
    def _translate_find(self, args):
        """find - buscar archivos"""
        if args:
            path = args[0] if not args[0].startswith('-') else "."
            name_pattern = ""
            for i, arg in enumerate(args):
                if arg == '-name' and i + 1 < len(args):
                    name_pattern = args[i + 1]
            if name_pattern:
                return f"Get-ChildItem -Path {path} -Recurse -Filter {name_pattern}"
            return f"Get-ChildItem -Path {path} -Recurse"
        return "Get-ChildItem -Recurse"
    
    def _translate_locate(self, args):
        """locate - buscar archivos en base de datos"""
        if args:
            return f"Get-ChildItem -Path C:\\ -Recurse -Filter *{args[0]}* -ErrorAction SilentlyContinue"
        return "Write-Output 'Especifica un patrón de búsqueda'"
    
    def _translate_whereis(self, args):
        """whereis - localizar binario/comando"""
        if args:
            return f"Get-Command {args[0]} -ErrorAction SilentlyContinue"
        return "Get-Command"
    
    def _translate_awk(self, args):
        """awk - procesamiento de texto (simplificado)"""
        return "# AWK complejo: usar PowerShell con -split o ConvertFrom-Csv"
    
    def _translate_sed(self, args):
        """sed - editor de flujo (simplificado)"""
        return "# SED: usar PowerShell -replace o Get-Content | ForEach-Object"
    
    def _translate_cut(self, args):
        """cut - cortar secciones de líneas"""
        return "# CUT: usar PowerShell -split o Select-Object"
    
    def _translate_sort(self, args):
        """sort - ordenar líneas"""
        if args:
            return f"Get-Content {args[0]} | Sort-Object"
        return "Sort-Object"
    
    def _translate_uniq(self, args):
        """uniq - eliminar líneas duplicadas"""
        if args:
            return f"Get-Content {args[0]} | Sort-Object -Unique"
        return "Sort-Object -Unique"
    
    def _translate_wc(self, args):
        """wc - contar líneas, palabras, caracteres"""
        if args:
            return f"Get-Content {args[0]} | Measure-Object -Line -Word -Character"
        return "Measure-Object -Line -Word -Character"