class NetworkCommands:
    """Traduce comandos de red comunes a PowerShell."""
    
    def _translate_ping(self, args):
        if args:
            return f"ping {args[0]}"
        return "ping"
    
    def _translate_curl(self, args):
        """curl - transferir datos"""
        cmd = ' '.join(args)
        url = next((arg for arg in args if arg.startswith("http")), None)
        
        if not url:
            return "Write-Host '❌ curl: falta la URL'"
        
        # Manejar | jq
        if "| jq" in cmd:
            return f"(Invoke-WebRequest {url}).Content | ConvertFrom-Json | Format-List"
        
        # Manejar -I (HEAD)
        if "-I" in args or "--head" in args:
            return f"Invoke-WebRequest -Uri {url} -Method Head"
        
        # Manejar -X POST
        if "-X" in args and "POST" in args:
            data = ""
            if "-d" in args:
                d_index = args.index("-d")
                if d_index + 1 < len(args):
                    data = args[d_index + 1]
            return f"Invoke-WebRequest -Uri {url} -Method POST -Body '{data}'"
        
        # Manejar -H (headers)
        if "-H" in args:
            headers = []
            i = 0
            while i < len(args):
                if args[i] == "-H" and i + 1 < len(args):
                    key, value = args[i + 1].split(":", 1)
                    headers.append(f"'{key.strip()}'='{value.strip()}'")
                    i += 2
                else:
                    i += 1
            header_block = "@{" + "; ".join(headers) + "}"
            return f"Invoke-WebRequest -Uri {url} -Headers {header_block}"
        
        # Por defecto
        return f"Invoke-WebRequest {url}"
    
    def _translate_wget(self, args):
        if args:
            url = args[0]
            output = args[1] if len(args) > 1 else "output"
            return f"Invoke-WebRequest -Uri {url} -OutFile {output}"
        return "Invoke-WebRequest"
    
    def _translate_ifconfig(self, args):
        return "ipconfig /all"
    
    def _translate_ip(self, args):
        if 'addr' in args or 'a' in args:
            return "Get-NetIPAddress"
        return "Get-NetAdapter"
    
    def _translate_netstat(self, args):
        return "netstat -an"
    
    def _translate_ss(self, args):
        return "Get-NetTCPConnection"
    
    def _translate_traceroute(self, args):
        if args:
            return f"tracert {args[0]}"
        return "tracert"
    
    def _translate_nslookup(self, args):
        if args:
            return f"nslookup {args[0]}"
        return "nslookup"
    
    def _translate_dig(self, args):
        if args:
            return f"Resolve-DnsName {args[0]}"
        return "Resolve-DnsName"
    
    def _translate_scp(self, args):
        return "Write-Host 'ℹ️ SCP: usa pscp (PuTTY) o Copy-Item con sesión SSH'"
    
    def _translate_ssh(self, args):
        if args:
            return f"ssh {args[0]}"
        return "ssh"
    
    def _translate_ftp(self, args):
        if args:
            return f"ftp {args[0]}"
        return "ftp"
    
    def _translate_telnet(self, args):
        if args:
            return f"telnet {args[0]}"
        return "telnet"
