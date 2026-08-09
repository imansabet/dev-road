#!/bin/bash

LOG_FILE="nginx-access.log"

if [ ! -f "$LOG_FILE" ]; then 
	echo "Error Log file '$LOG_FILE' not found!"
	exit 1
fi
echo  "''''''''''''''''''''''''''''''''''"
echo "       Nginx Log Analyser    "
echo  "''''''''''''''''''''''''''''''''''"

echo "Top 5 addresses with the most requests: " 
awk '{print $1}' "$LOG_FILE" | sort | uniq -c | sort -nr | head -5 | \
    awk '{printf "%-20s - %s requests\n", $2 , $1}'	
echo ""

	
echo "Top 5 most requested paths:"
awk '{print $7}' "$LOG_FILE" | sort | uniq -c | sort -nr | head -5 | \
    awk '{printf "%-30s - %s requests\n", $2, $1}'
echo ""

echo "Top 5 response status codes:"
awk '{print $9}' "$LOG_FILE" | sort | uniq -c | sort -nr | head -5 | \
    awk '{printf "%-10s - %s requests\n", $2, $1}'
echo ""


echo "Top 5 user agents:"
awk -F'"' '{print $6}' "$LOG_FILE" | sort | uniq -c | sort -nr | head -5 | \
    awk '{count=$1; $1=""; printf "%s - %s requests\n", substr($0,2), count}'
echo ""

echo " ----------------TheEnd------------------- "
