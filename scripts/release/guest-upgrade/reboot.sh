#!/bin/bash
set -euxo pipefail
systemctl is-active try-sigmaos-update-repository.service
systemctl is-active try-sigmaos-system-ownership.service
[[ $(pacman -Q try-sigmaos-runtime) == "try-sigmaos-runtime $CANDIDATE_RUNTIME" ]]
[[ $(cat /usr/share/sigmaos/version) == "$CANDIDATE_VERSION" ]]
sha256sum -c "$HOME/upgrade-preserve.sha256"
# The update left the camera and battery modules for the running kernel.
lsmod | grep -q '^try_sigmaos_battery '
[[ -c /dev/video42 ]]
# Later boots, including the older image, neither duplicate nor drop the
# pinch loader or the personal override.
sha256sum -c "$HOME/upgrade-input-after.sha256"
for path in /etc /usr /usr/lib /usr/share; do
  [[ $(stat -c '%u:%g' "$path") == 0:0 ]]
done
sudo pacman -Dk
sha256sum -c "$HOME/upgrade-nvim.sha256"
[[ $(readlink /usr/bin/sigmaos-nvim-refresh) == "$(cat "$HOME/upgrade-nvim-link")" ]]
for helper in /usr/bin/sigmaos-nvim-refresh /usr/bin/sigmaos-nvim-setup; do
  [[ $(pacman -Qqo "$helper") == sigmaos-nvim ]]
done
sudo pacman -Qk try-sigmaos-runtime
sudo pacman -Qk sigmaos-nvim
expected_theme_link="../../../../.local/state/sigmaos/current/theme/neovim.lua"
[[ $(readlink /etc/skel/.config/nvim/lua/plugins/theme.lua) == "$expected_theme_link" ]]
[[ $(readlink "$HOME/.config/nvim/lua/plugins/theme.lua") == "$expected_theme_link" ]]
sudo systemctl restart try-sigmaos-update-repository.service
systemctl is-active try-sigmaos-update-repository.service
[[ ! -e /var/lib/pacman/db.lck ]]
sync
