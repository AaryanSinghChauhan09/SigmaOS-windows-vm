# SigmaOS-windows-vm

Try SigmaOS for Windows - Windows VM guest image tooling and qualification

**Status:** Implemented · python · GPL-3.0-or-later

## Component Contract

- **Provides:** `sigmaos-windows-vm`
- **Depends on:** none declared
- **Test evidence:** `GitHub Actions CI workflow present`

## Overview

</p>

<h1 align="center">Try SigmaOS for Windows</h1>

<p align="center">The full SigmaOS desktop, running in a window on your Windows PC.</p>

<p align="center">
  <strong><a href="https://github.com/SigmaOS/try-sigmaos-windows/releases/latest/download/TrySigmaOS.exe">Download TrySigmaOS.exe</a></strong>
  &nbsp;·&nbsp; <a href="https://github.com/SigmaOS/try-sigmaos-windows/releases/latest/download/TrySigmaOS.exe.sha256">SHA256</a>
  &nbsp;·&nbsp; <a href="https://github.com/SigmaOS/try-sigmaos-windows/releases/latest">Latest release</a>
</p>

<p align="center">Windows 10 or 11 · x86_64 · Hardware virtualization required</p>

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="docs/images/try-sigmaos-windows-still.jpg">
  <img src="docs/images/try-sigmaos-windows.gif" width="960" alt="The SigmaOS pixel wordmark appears, then the SigmaOS desktop is shown in a Try SigmaOS window on Windows 11">
</picture>

Try SigmaOS runs [SigmaOS](https://sigmaos.org) in a virtual machine. You can explore its apps, themes, and keyboard-first workflow without repartitioning your drive or leaving Windows. Your Linux files persist between sessions.

<a id="try-it"></a>

## Get started

1. **Download and open [TrySigmaOS.exe](https://github.com/SigmaOS/try-sigmaos-windows/releases/latest/download/TrySigmaOS.exe).** The launcher is about 10 MB and is signed by Brandon South. You can check the signature in the file's **Properties > Digital Signatures** tab.
2. **Choose where to keep SigmaOS.** The default is `%LOCALAPPDATA%\TrySigmaOS`. Setup may enable Windows Hypervisor Platform and request one restart.
3. **Set up your own account, or pick the quick start.** Your own account is the default. The app then downloads and verifies the graphics runtime and guest image, about 2 GB in total, and starts SigmaOS. SigmaOS's setup asks for your username and password; the quick start skips that form and signs in as `sigmaos` / `sigmaos`. Once the desktop opens, press **Super+Space** for the SigmaOS menu and **Super+K** to see the keybindings.

See the [user guide](docs/USER-GUIDE.md) for updates, shortcuts, storage, settings, and removal.

## What you can do

- **Use the whole desktop.** Hyprland, SigmaOS's apps, themes, menus, notifications, and screensavers run inside the window.
- **Move between Windows and SigmaOS.** Share text, images, files, and folders through the clipboard and the optional shared folder. Drop Windows files onto an open Files folder or onto an app, such as a browser upload area.
- **Use your hardware.** Supported graphics drivers can render through VirGL and Venus Vulkan. The launcher falls back to CPU rendering when that path is unavailable.
- **Make it yours.** Choose a display, audio devices, resource profile, and optional fullscreen or direct-launch shortcuts. Windows Hello for guest `sudo` is available for personalized accounts.
- **Keep your work.** The guest disk persists, with backup, restore, reset, and update controls.
- **Take it with you.** When you install SigmaOS for real, one command brings your settings, apps, files, and projects over from the trial. See [moving to a real install](docs/MIGRATION.md).

[Watch the Windows demo](https://trysigmaos.com/images/try/windows.mp4) or read the [compatibility guide](docs/COMPATIBILITY.md) for the current hardware and application limits.

## Before you start

*See `../README.md` for full documentation.*

## See Also

- [Repository](https://github.com/AaryanSinghChauhan09/SigmaOS-windows-vm)
- [README](../README.md) · [AGENTS](../AGENTS.md) · [COMPONENT.toml](../COMPONENT.toml)
- [SigmaOS Fleet Registry](https://github.com/AaryanSinghChauhan09/SigmaOS)
- [SigmaOS Documentation](https://github.com/AaryanSinghChauhan09/SigmaOS/wiki)
