<p align="center">
  <img src="./assets/anton-banner.svg" alt="Bertram Gilfoyle — Systems Architect" />
</p>

<p align="center">
  <a href="https://g1lf0ylehatedinesh.github.io"><b>[ Launch Live Anton Terminal Console ]</b></a> &nbsp;•&nbsp;
  <a href="https://github.com/g1lf0ylehatedinesh?tab=repositories"><b>[ Repositories ]</b></a> &nbsp;•&nbsp;
  <a href="https://gist.github.com/g1lf0ylehatedinesh"><b>[ Hardened Config Gists ]</b></a>
</p>

### `$ cat /etc/motd`

If you're looking at my GitHub to evaluate my *"culture fit"*, save us both the time and close the tab.

I design fault-tolerant distributed infrastructure, harden kernels, and keep bare-metal clusters running while cleaning up after developers who think `npm install` is a systems architecture decision.

<p align="center">
  <img src="./assets/neofetch.svg" alt="Gilfoyle neofetch" />
</p>

<p align="center">
  <img src="./assets/anton-telemetry.svg" alt="Anton Live Telemetry" />
</p>

<p align="center">
  <img src="./assets/stack-breakdown.svg" alt="Stack Breakdown" />
</p>

<p align="center">
  <img src="./assets/dinesh-incident-log.svg" alt="Dinesh Incident Counter" />
</p>

---

### `$ ls -la ~/repos`

| Repository | Purpose | Status |
| :--- | :--- | :--- |
| [**`anton`**](https://github.com/g1lf0ylehatedinesh/anton) | Bare-metal liquid-cooled cluster provisioning & thermal telemetry | `v6.6.6-baremetal` |
| [**`son-of-anton`**](https://github.com/g1lf0ylehatedinesh/son-of-anton) | Autonomous bug eradication via aggressive code deletion | `v2.0.0-dinesh-eradication` |
| [**`you-suffer-btc-alert`**](https://github.com/g1lf0ylehatedinesh/you-suffer-btc-alert) | Bitcoin profitability watchdog playing Napalm Death on margin drops | `listening` |
| [**`pipernet-mesh`**](https://github.com/g1lf0ylehatedinesh/pipernet-mesh) | Zero-trust peer-to-peer routing prototype without central servers | `compiles -Werror` |
| [**`dinesh-code-linter`**](https://github.com/g1lf0ylehatedinesh/dinesh-code-linter) | Pre-merge gatekeeper rejecting bloated dependencies & Dinesh PRs | `enforcing` |
| [**`g1lf0ylehatedinesh.github.io`**](https://g1lf0ylehatedinesh.github.io) | Interactive Anton web terminal console (zero framework bloat) | `live` |

---

### `$ grep -rn "competence" ./stack`

| Domain | What I Use | What I Refuse to Touch |
| :--- | :--- | :--- |
| **Compute** | Bare-metal Linux, custom racks (`Anton`) | Serverless hype, *"we'll just scale it in the cloud"* |
| **Systems & Net** | `C`, `Assembly`, `Bash`, `Python`, `OpenBSD` | Bloated frameworks & 400 MB `node_modules` |
| **Security** | Zero-trust, hardware keys, `libsodium`, `WireGuard` | *"It works on my machine"* |
| **Code Review** | `git blame` + public humiliation | Dinesh's pull requests |

---

### `$ ls ~/gists`

| Hardened Snippets & Post-Mortems |
| :--- |
| [The only acceptable .vimrc (arrow keys disabled, mouse disabled)](https://gist.github.com/g1lf0ylehatedinesh/7d4b6301edef5c54b6c2bc6b757745de) |
| [OpenBSD pf.conf: block AWS metadata, Java CDNs, and Dinesh's laptop MAC](https://gist.github.com/g1lf0ylehatedinesh/56e110f0e8b05214eb7dceaaf36ed0f6) |
| [Post-Mortem #404: Why Dinesh should never hold production SSH keys](https://gist.github.com/g1lf0ylehatedinesh/91b2e6327c3f097ca7ef3e128cb4d4de) |

---

<details>
<summary><b><code>$ cat ~/.vimrc</code></b> — Expand to see the only acceptable editor config</summary>

```vim
set nocompatible
syntax on
set number relativenumber
set mouse=
" Arrow keys disabled. If you reach for them, find another profession.
noremap <Up> <Nop>
noremap <Down> <Nop>
noremap <Left> <Nop>
noremap <Right> <Nop>
```

</details>

<details>
<summary><b><code>$ cat /etc/hosts</code></b> — Expand perimeter DNS sinkhole</summary>

```text
0.0.0.0  linkedin.com
0.0.0.0  aws.amazon.com
0.0.0.0  console.cloud.google.com
0.0.0.0  oracle.com
0.0.0.0  dinesh-portfolio.io
```

</details>

<details>
<summary><b><code>$ tail -n 4 /var/log/son_of_anton.log</code></b> — Expand autonomous incident log</summary>

```log
[INFO]  Scanning repository for suboptimal abstractions...
[WARN]  Detected catastrophic inefficiency introduced by @dinesh
[EXEC]  Applying autonomous optimization: deleting offending module
[OK]    System stability restored. You're welcome.
```

</details>

---

<p align="center">
  <sub>No, I am not hiring, looking for "exciting opportunities", or jumping on a quick 15-minute sync.</sub>
</p>
