# Changelog

## Unreleased

### Added

- Add CONTRIBUTING.md (2026-12-02, `244a1e8`)
- Add SECURITY.md (2026-12-02, `9679ade`)
- Add docs directory (2026-12-02, `2dd11e3`)
- Add CHANGELOG.md (2026-12-02, `1a4c24b`)
- Add Wiki documentation link to README (2026-11-24, `2f253ac`)
- Add AGENTS.md and COMPONENT.tomL (2026-11-23, `cbeb81a`)

### Fixed

- refresh runtime patch digests after the branding sweep (2026-12-07, `466e854`)
- emit the guest importer under its upstream wire names (2026-12-07, `efba6d2`)
- restore guest-build patch series broken by the branding sweep (2026-12-07, `4897317`)
- restore remaining upstream repo references and dead trysigmaos.com links (2026-12-07, `e77bd4e`)
- restore upstream release wire-contract names broken by branding sweep (2026-12-07, `aca5af0`)
- Fix the guest freeze when a Vulkan app closes and another starts (#416) (2026-11-15, `bc65f3f`)

### Changed

- restore the guest-internal probe scripts to upstream (2026-12-07, `1fe12dd`)
- Refresh the guest package lock (2026-11-30, `321405c`)
- standardize to GPL-3.0-or-later (2026-11-30, `4de8a8c`)
- tools-sigmaos v2.1: dual manifest dep parsing + check command (2026-11-24, `564bb20`)
- Upgrade tools-sigmaos.sh to v2 with interconnect commands (2026-11-24, `60d3ec9`)
- SigmaOS fork branding (2026-11-23, `3216487`)
- Refresh the guest package lock (#433) (2026-11-20, `3d6ebe9`)
- Pin runtime r28 (#434) (2026-11-20, `26e19b0`)
- Give each display its own synced mode (#432) (2026-11-20, `ab4e181`)
- Prepare the v0.16.0 changelog and release notes (#431) (2026-11-20, `d4dc0ec`)
- Keep the window's size when the guest catches up after full screen (#428) (2026-11-19, `82c2444`)
- Leave the window alone while SDL switches full screen (#429) (2026-11-18, `9f169de`)
- Judge QEMU's Ctrl+Alt hotkeys by their own key events (#427) (2026-11-18, `eb63ddc`)
- Refresh the guest package lock (#426) (2026-11-18, `f8ed41d`)
- Keep each display window's pointer on its own screen (#425) (2026-11-18, `885d889`)
