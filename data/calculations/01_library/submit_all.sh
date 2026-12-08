#!/bin/bash
# Submit every job in this bundle that has not finished. Safe to re-run.
# Usage: ./submit_all.sh [subfolder-prefix]
cd "$(dirname "$0")"
SUB=sbatch
n=0
while IFS= read -r d; do
  case "$d" in "$1"*) ;; *) continue ;; esac
  if [ -f "$d/DONE" ]; then continue; fi
  if [ -f "$d/SUBMITTED" ] && [ ! -f "$d/FAILED" ]; then continue; fi
  ( cd "$d" && $SUB run.sh && touch SUBMITTED ) && n=$((n+1))
done < jobs.txt
echo "submitted $n job(s)"
