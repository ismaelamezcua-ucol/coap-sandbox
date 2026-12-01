#!/usr/bin/env bash
set -e

IFACE="eth0"

case "$1" in
  loss)
    echo "Applying 30% packet loss on $IFACE"
    tc qdisc replace dev "$IFACE" root netem loss 30%
    ;;
  delayloss)
    echo "Applying 250ms RTT delay + 5% packet loss on $IFACE"
    tc qdisc replace dev "$IFACE" root netem delay 250ms 20ms loss 5%
    ;;
  reset)
    echo "Clearing netem rules on $IFACE"
    tc qdisc del dev "$IFACE" root 2>/dev/null || true
    ;;
  status)
    tc qdisc show dev "$IFACE"
    ;;
  *)
    echo "Usage: netem {loss|delayloss|reset|status}"
    exit 1
    ;;
esac
