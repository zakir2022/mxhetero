#!/bin/bash
# Count finished, failed and pending jobs.
cd "$(dirname "$0")"
done=0; failed=0; pending=0
while IFS= read -r d; do
  if [ -f "$d/DONE" ]; then done=$((done+1));
  elif [ -f "$d/FAILED" ]; then failed=$((failed+1)); echo "FAILED: $d";
  else pending=$((pending+1)); fi
done < jobs.txt
echo "done $done  failed $failed  pending $pending"
