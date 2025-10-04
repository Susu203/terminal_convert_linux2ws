class FileCommands:
    """Traduce comandos de gestión de archivos de Unix a PowerShell."""

    def _translate_ls(self, args):
        flags = ''.join(arg for arg in args if arg.startswith('-'))
        paths = [arg for arg in args if not arg.startswith('-')]
        cmd = f"Get-ChildItem {' '.join(paths) if paths else '.'}"

        if 'a' in flags:
            cmd += " -Force"
        if 'l' in flags:
            cmd += " | Format-Table -AutoSize"
        return cmd

    def _translate_pwd(self, args):
        return "Get-Location"

    def _translate_cd(self, args):
        return f"Set-Location {' '.join(args) if args else '~'}"

    def _translate_cat(self, args):
        if not args:
            return "Write-Host '❌ cat: falta el archivo'"
        return f"Get-Content {' '.join(args)}"

    def _translate_mv(self, args):
        if len(args) < 2:
            return "Write-Host '❌ mv: faltan origen y destino'"
        return f"Move-Item {args[0]} {args[1]}"

    def _translate_cp(self, args):
        flags = [arg for arg in args if arg.startswith('-')]
        paths = [arg for arg in args if not arg.startswith('-')]
        if len(paths) < 2:
            return "Write-Host '❌ cp: faltan origen y destino'"
        cmd = "Copy-Item"
        if '-r' in flags or '-R' in flags:
            cmd += " -Recurse"
        return f"{cmd} {paths[0]} {paths[1]}"

    def _translate_rm(self, args):
        flags = [arg for arg in args if arg.startswith('-')]
        paths = [arg for arg in args if not arg.startswith('-')]
        if not paths:
            return "Write-Host '❌ rm: falta el archivo o directorio'"
        cmd = "Remove-Item"
        if any(f in flags for f in ['-r', '-rf', '-R']):
            cmd += " -Recurse"
        if any(f in flags for f in ['-f', '-rf']):
            cmd += " -Force"
        return f"{cmd} {' '.join(paths)}"

    def _translate_mkdir(self, args):
        flags = [arg for arg in args if arg == '-p']
        paths = [arg for arg in args if arg != '-p']
        if not paths:
            return "Write-Host '❌ mkdir: falta el nombre del directorio'"
        cmd = "New-Item -ItemType Directory"
        if flags:
            cmd += " -Force"
        return f"{cmd} -Path {' '.join(paths)}"

    def _translate_rmdir(self, args):
        if not args:
            return "Write-Host '❌ rmdir: falta el directorio'"
        return f"Remove-Item -Recurse -Force {' '.join(args)}"

    def _translate_touch(self, args):
        if not args:
            return "Write-Host '❌ touch: falta el nombre del archivo'"
        return ' ; '.join([f"New-Item -ItemType File -Path {file} -Force" for file in args])

    def _translate_echo(self, args):
        text = ' '.join(args).replace('"', '`"')
        return f'Write-Output "{text}"'

    def _translate_tree(self, args):
        path = args[0] if args else "."
        return f"tree {path} /F"

    def _translate_stat(self, args):
        return f"Get-Item {args[0] if args else '.'} | Format-List *"

    def _translate_du(self, args):
        path = args[0] if args else "."
        return f"Get-ChildItem {path} -Recurse | Measure-Object -Property Length -Sum"

    def _translate_df(self, args):
        return "Get-PSDrive -PSProvider FileSystem"

    def _translate_head(self, args):
        n = "10"
        file = None
        for i, arg in enumerate(args):
            if arg == '-n' and i + 1 < len(args):
                n = args[i + 1]
            elif not arg.startswith('-'):
                file = arg
        return f"Get-Content {file} -Head {n}" if file else f"Select-Object -First {n}"

    def _translate_tail(self, args):
        n = "10"
        file = None
        follow = '-f' in args
        for i, arg in enumerate(args):
            if arg == '-n' and i + 1 < len(args):
                n = args[i + 1]
            elif not arg.startswith('-'):
                file = arg
        if not file:
            return f"Select-Object -Last {n}"
        return f"Get-Content {file} -Tail {n}{' -Wait' if follow else ''}"

    def _translate_diff(self, args):
        if len(args) < 2:
            return "Write-Host '❌ diff: se requieren dos archivos'"
        return f"Compare-Object (Get-Content {args[0]}) (Get-Content {args[1]})"

    def _translate_less(self, args):
        return f"Get-Content {args[0]} | Out-Host -Paging" if args else "Out-Host -Paging"

    def _translate_more(self, args):
        return f"Get-Content {args[0]} | more" if args else "more"

    def _translate_file(self, args):
        return f"Get-Item {args[0] if args else '.'} | Select-Object Name, Extension, Length"

    def _translate_tar(self, args):
        return "# TAR: usar tar.exe o Compress-Archive/Expand-Archive"

    def _translate_zip(self, args):
        if len(args) >= 2:
            return f"Compress-Archive -Path {args[1]} -DestinationPath {args[0]}"
        return "Write-Host '❌ zip: faltan archivo y destino'"

    def _translate_unzip(self, args):
        if not args:
            return "Write-Host '❌ unzip: falta el archivo zip'"
        dest = args[1] if len(args) > 1 else "."
        return f"Expand-Archive -Path {args[0]} -DestinationPath {dest}"

    def _translate_gzip(self, args):
        return "# GZIP: no nativo en PowerShell, usar 7zip o Compress-Archive"

    def _translate_gunzip(self, args):
        return "# GUNZIP: no nativo en PowerShell, usar 7zip o Expand-Archive"

    def _translate_chmod(self, args):
        return "# CHMOD: usar icacls o Set-Acl en PowerShell"

    def _translate_chown(self, args):
        return "# CHOWN: usar takeown /f archivo o Set-Acl"

    def _translate_chgrp(self, args):
        return "# CHGRP: usar icacls /setowner"

    def _translate_umask(self, args):
        return "# UMASK: no tiene equivalente directo en Windows"
