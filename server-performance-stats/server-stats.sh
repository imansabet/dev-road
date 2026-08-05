#!/bin/bash

echo "=========================================="
echo "        Server Performance Statistics"
echo "=========================================="

echo
echo "System Information"
echo "------------------"
echo "Hostname      : $(hostname)"
echo "Date          : $(date)"
echo "Kernel        : $(uname -r)"
echo "Architecture  : $(uname -m)"

echo
echo "Uptime"
echo "------"
uptime

echo
echo "CPU Usage"
echo "---------"
top -bn1 | grep "Cpu(s)"

echo
echo "Memory Usage"
echo "------------"
free -h

echo
echo "Disk Usage"
echo "----------"
df -h /

echo
echo "Load Average"
echo "------------"
cat /proc/loadavg

echo
echo "Logged-in Users"
echo "---------------"
who

echo
echo "Total Processes"
echo "---------------"
ps -e | wc -l

echo
echo "Top 5 Processes by CPU"
echo "----------------------"
ps -eo pid,user,%cpu,%mem,comm --sort=-%cpu | head -n 6

echo
echo "Top 5 Processes by Memory"
echo "-------------------------"
ps -eo pid,user,%cpu,%mem,comm --sort=-%mem | head -n 6
