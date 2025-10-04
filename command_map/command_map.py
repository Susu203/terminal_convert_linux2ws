# commands/command_map.py

def build_command_map(file_cmds, search_cmds, system_cmds, network_cmds, process_cmds, util_cmds):
    """
    Devuelve el diccionario completo de traducciones de comandos.
    Cada parámetro es una instancia de la clase correspondiente (FileCommands, SearchCommands, etc.)
    """

    return {
        # 📂 Archivos y directorios
        'ls': file_cmds._translate_ls,
        'pwd': file_cmds._translate_pwd,
        'cd': file_cmds._translate_cd,
        'cat': file_cmds._translate_cat,
        'mv': file_cmds._translate_mv,
        'cp': file_cmds._translate_cp,
        'rm': file_cmds._translate_rm,
        'mkdir': file_cmds._translate_mkdir,
        'rmdir': file_cmds._translate_rmdir,
        'touch': file_cmds._translate_touch,
        'echo': file_cmds._translate_echo,
        'tree': file_cmds._translate_tree,
        'stat': file_cmds._translate_stat,
        'du': file_cmds._translate_du,
        'df': file_cmds._translate_df,

        # 🔍 Búsqueda y filtrado
        'grep': search_cmds._translate_grep,
        'find': search_cmds._translate_find,
        'locate': search_cmds._translate_locate,
        'whereis': search_cmds._translate_whereis,
        'awk': search_cmds._translate_awk,
        'sed': search_cmds._translate_sed,
        'cut': search_cmds._translate_cut,
        'sort': search_cmds._translate_sort,
        'uniq': search_cmds._translate_uniq,
        'wc': search_cmds._translate_wc,

        # 🧩 Comparación y visualización
        'head': file_cmds._translate_head,
        'tail': file_cmds._translate_tail,
        'diff': file_cmds._translate_diff,
        'less': file_cmds._translate_less,
        'more': file_cmds._translate_more,
        'file': file_cmds._translate_file,

        # 📦 Compresión / empaquetado
        'tar': file_cmds._translate_tar,
        'zip': file_cmds._translate_zip,
        'unzip': file_cmds._translate_unzip,
        'gzip': file_cmds._translate_gzip,
        'gunzip': file_cmds._translate_gunzip,

        # ⚙️ Permisos y propietarios
        'chmod': file_cmds._translate_chmod,
        'chown': file_cmds._translate_chown,
        'chgrp': file_cmds._translate_chgrp,
        'umask': file_cmds._translate_umask,

        # 🧠 Información del sistema
        'uname': system_cmds._translate_uname,
        'hostname': system_cmds._translate_hostname,
        'uptime': system_cmds._translate_uptime,
        'whoami': system_cmds._translate_whoami,
        'who': system_cmds._translate_who,
        'id': system_cmds._translate_id,
        'date': system_cmds._translate_date,
        'cal': system_cmds._translate_cal,
        'env': system_cmds._translate_env,
        'set': system_cmds._translate_set,

        # 🧩 Alias y shell
        'alias': system_cmds._translate_alias,
        'unalias': system_cmds._translate_unalias,
        'history': system_cmds._translate_history,
        'clear': system_cmds._translate_clear,
        'exit': system_cmds._translate_exit,
        'source': system_cmds._translate_source,

        # 🧰 Administración / root
        'sudo': system_cmds._translate_sudo,
        'su': system_cmds._translate_su,
        'apt-get': system_cmds._translate_apt_get,
        'apt': system_cmds._translate_apt,
        'yum': system_cmds._translate_yum,
        'dnf': system_cmds._translate_dnf,
        'pacman': system_cmds._translate_pacman,

        # 🧠 Procesos
        'ps': process_cmds._translate_ps,
        'top': process_cmds._translate_top,
        'htop': process_cmds._translate_htop,
        'kill': process_cmds._translate_kill,
        'killall': process_cmds._translate_killall,
        'jobs': process_cmds._translate_jobs,
        'bg': process_cmds._translate_bg,
        'fg': process_cmds._translate_fg,

        # 🌐 Red
        'ping': network_cmds._translate_ping,
        'curl': network_cmds._translate_curl,
        'wget': network_cmds._translate_wget,
        'ifconfig': network_cmds._translate_ifconfig,
        'ip': network_cmds._translate_ip,
        'netstat': network_cmds._translate_netstat,
        'ss': network_cmds._translate_ss,
        'traceroute': network_cmds._translate_traceroute,
        'nslookup': network_cmds._translate_nslookup,
        'dig': network_cmds._translate_dig,
        'scp': network_cmds._translate_scp,
        'ssh': network_cmds._translate_ssh,
        'ftp': network_cmds._translate_ftp,
        'telnet': network_cmds._translate_telnet,

        # 🧹 Limpieza y mantenimiento
        'sync': system_cmds._translate_sync,
        'shutdown': system_cmds._translate_shutdown,
        'reboot': system_cmds._translate_reboot,
        'sleep': system_cmds._translate_sleep,
        'timeout': system_cmds._translate_timeout,
        'cron': system_cmds._translate_cron,
        'crontab': system_cmds._translate_crontab,

        # 🧭 Utilidades varias
        'which': util_cmds._translate_which,
        'man': util_cmds._translate_man,
        'basename': util_cmds._translate_basename,
        'dirname': util_cmds._translate_dirname,
        'xargs': util_cmds._translate_xargs,
        'yes': util_cmds._translate_yes,
        'printf': util_cmds._translate_printf,
        'expr': util_cmds._translate_expr,
    }
