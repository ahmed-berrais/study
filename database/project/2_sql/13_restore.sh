#!/bin/bash
FILE="$1"
DATABASE="${2:-showroom_meuble}"
if [ ! -f "$FILE" ]; then
    echo "Usage: ./13_restore.sh backups/file.sql [database_name]"
    exit 1
fi
if mysql -u root -p -e "CREATE DATABASE IF NOT EXISTS $DATABASE CHARACTER SET utf8mb4; USE $DATABASE; SOURCE $FILE;"; then
    echo "Database $DATABASE restored from $FILE"
else
    echo "Restore failed"
    exit 1
fi
