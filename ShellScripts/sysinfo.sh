#!/bin/bash

# Author: Rinki
# Purpose: Display system information report

echo "======================================"
echo "       SYSTEM INFORMATION REPORT"
echo "======================================"
echo "Name: Rinki"
echo "Roll Number: 2601010162"
echo "Date: $(date)"
echo

echo "CPU INFORMATION"
echo "CPU Model: $(lscpu | grep 'Model name' | head -1 | cut -d ':' -f2 | xargs)"
echo "CPU Cores: $(nproc)"
echo

echo "MEMORY INFORMATION"
free -h | awk '/Mem:/ {print "Total Memory: " $2 "\nUsed Memory: " $3}'
echo

echo "TOP 3 PROCESSES BY CPU USAGE"
ps -eo pid,comm,%cpu --sort=-%cpu | head -4
echo

echo "Report generated successfully."
