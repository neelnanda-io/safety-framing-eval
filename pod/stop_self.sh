#!/bin/bash
# Stop this rented machine from inside it. Run as root, from the job's finisher and from its dead-man timer.
#
# Why this exists (found 24 Nov 2026): pod/offline.sh removes every name server so the model under test cannot reach the
# internet by name. After that `runpodctl` cannot look up api.runpod.io, so an on-machine "stop" logs that it is stopping
# and the machine keeps running. This script puts the saved resolver back first (the harness has finished, or has hung,
# by the time it runs, so doing so no longer matters) and then stops the machine, retrying a few times.
#
# The laptop-side stopper is still required: this is the second line of defence, not the only one.
# Usage: bash /root/sfe/pod/stop_self.sh   (needs RUNPOD_POD_ID, which RunPod sets on every machine)
set -u
[ -f /root/resolv.conf.bak ] && cp /root/resolv.conf.bak /etc/resolv.conf
ID="${RUNPOD_POD_ID:?RUNPOD_POD_ID is not set}"
for attempt in 1 2 3 4 5 6; do
  if getent hosts api.runpod.io >/dev/null 2>&1; then
    # the command's word order differs between runpodctl versions: try both, stop never delete
    if runpodctl pod stop "$ID" 2>/dev/null || runpodctl stop pod "$ID"; then echo "STOP_SELF_SENT attempt $attempt"; exit 0; fi
  else
    echo "stop_self: api.runpod.io does not resolve yet (attempt $attempt)"
  fi
  sleep 20
done
echo "STOP_SELF_FAILED"
exit 1
