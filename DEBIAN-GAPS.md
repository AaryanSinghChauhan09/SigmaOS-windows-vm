# SigmaOS-windows-vm — Gaps to Become a Complete Debian Linux Distribution Component

> **Component:** `SigmaOS-windows-vm` · **Language:** `python` · **Declared Status:** `Implemented`
> **Description:** Try SigmaOS for Windows - Windows VM guest image tooling and qualification

## Current Debian-Track Readiness Snapshot

- **`.deb` Builder (`scripts/build-deb.sh` / `debian/control`):** Missing
- **Registered in `SigmaOS-pkgs-deb` (`trixie-sigmaos`):** No
- **`debian/` Packaging Metadata:** Missing
- **Tests (`tests/` or inline):** Missing
- **CI Workflows (`.github/workflows/`):** Present
- **Wiki Staging (`wiki/Home.md`):** Present
- **Contract Provides:** `sigmaos-windows-vm`
- **Next Declared Milestone:** None declared

## Gaps to Fill for Full Debian Distribution Parity

- [ ] **Debian `.deb` builder missing:** Add `scripts/build-deb.sh` (or `debian/control` + `debian/rules`) with `Architecture`, `Depends`, `Description`, `conffiles`, `changelog.Debian.gz`, DEP-5 `copyright`, and compressed manpage(s).
- [ ] **Not registered in `trixie-sigmaos` APT overlay:** Register this component in `SigmaOS-pkgs-deb/tests/components.list` so it is built, lintian-checked, and published to `trixie-sigmaos`.
- [ ] **Missing `debian/` metadata:** Add `debian/changelog` and DEP-5 `debian/copyright` for reproducible `.deb` packaging.
- [ ] **Add automated test suite (`tests/`):** Add `bash -n`/smoke/integration tests covering CLI flags, exit codes, and error paths.
- [ ] **Clean-room `piuparts` & `autopkgtest` (DEP-8):** Verify install -> upgrade -> purge lifecycle in a clean `debian:trixie` chroot (`piuparts`) and add `debian/tests/control` smoke tests.
- [ ] **Reproducible build & multiarch parity:** Verify deterministic output with pinned `SOURCE_DATE_EPOCH` and cross-build parity for both `amd64` and `arm64`.

## References

- [SigmaOS Debian Edition & Packaging Guide](https://github.com/AaryanSinghChauhan09/SigmaOS/wiki/Debian-Edition-And-Packaging-Guide)
- [SigmaOS Debian & Derivatives Gap Analysis](https://github.com/AaryanSinghChauhan09/SigmaOS/wiki/Debian-And-Derivatives-Gap-Analysis)
- [SigmaOS-pkgs-deb Overlay](https://github.com/AaryanSinghChauhan09/SigmaOS-pkgs-deb)
- [SigmaOS-ISO Live & Installer](https://github.com/AaryanSinghChauhan09/SigmaOS-ISO)
