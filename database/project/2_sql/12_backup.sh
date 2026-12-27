#!/bin/bash
cd "$(dirname "$0")"
mkdir -p backups
FILE="backups/showroom_meuble_$(date +%Y-%m-%d_%H-%M).sql"
if mysqldump -u root -p --single-transaction --routines --triggers showroom_meuble > "$FILE"; then
    echo "Backup saved in $FILE"
else
    rm -f "$FILE"
    echo "Backup failed"
    exit 1
fi
