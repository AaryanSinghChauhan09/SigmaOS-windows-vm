#!/bin/bash
set -euxo pipefail
[[ ! -e /var/lib/pacman/db.lck && ! -L /var/lib/pacman/db.lck ]]
pacman -Q try-sigmaos-recovery-test
sudo pacman -Qk try-sigmaos-recovery-test
db_status=0
sudo pacman -Dk > /tmp/package-db-current.log 2>&1 || db_status=$?
[[ $db_status == "$(cat "$HOME/package-db-baseline.status")" ]]
cmp "$HOME/package-db-baseline.log" /tmp/package-db-current.log
cat /tmp/package-db-current.log
sha256sum -c "$HOME/package-recovery.sha256"
[[ $(cat /usr/share/try-sigmaos-recovery-test/data) == 'fixture package data' ]]
