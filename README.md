<p align="center"><strong>owo</strong></p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/header-neofetch-niko-right.gif" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/header-neofetch-niko-right-light3.gif" />
    <img src="./assets/header-neofetch-niko-right.gif" alt="Neofetch terminal over Niko fishing in OneShot" width="960" />
  </picture>
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/title-typing.gif" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/title-typing-light.gif" />
    <img src="./assets/title-typing.gif" alt="hey, i'm jason" width="640" />
  </picture>
</p>

---

I like turning half-formed ideas into working software — even when the idea is only about 20% sensible. A lot of my GitHub is a trail of native macOS apps, Linux experiments, jailbroken-Kindle projects, satellite tools, and desktop companions that started as “how hard can this be?”

My usual process is: get interested in something, learn just enough to build it, then either polish it, leave it as a prototype, or wander off to the next idea. So this profile is less “finished products only” and more “things I actually built while figuring stuff out.”

- **Right now:** optimizing and diving into Sikarugir configs to get various Windows games running fast on Mac.
- **Currently into:** native macOS apps, Linux/rice experiments, Kindles, satellites/RF, GPU toys, animated desktop nonsense — and Bocchi the Rock, Undertale, Deltarune, Gravity Falls, OneShot, and Hollow Knight.
- **Working style:** build first, polish if it survives, document the weird parts, move on if it doesn't.
- **Honest disclaimer:** I am not an expert in every language listed below. Several were learned just deeply enough to finish — or abandon — a particular experiment.

<p align="center">
  <strong>Experience with pentesting:</strong> Wireshark, Flipper Zero, hashcat etc. <em>Doing SDR, LiDAR, and recent MeltyBrain build + Hyprland rice, and taking apart computer.</em> Note: pictures coming soon for all. Currently trying to take apart a 3000 G430 to make a transparent LCD. Experimenting with ev3DEV.
</p>

<p align="center">
  <img src="./assets/currently-doing.png" alt="Currently doing: pentesting, SDR, LiDAR, MeltyBrain build, Hyprland rice, taking apart computers, ev3DEV" width="640" />
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/spotify-bocchi-dark.gif" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/spotify-bocchi-light.gif" />
    <img src="./assets/spotify-bocchi-dark.gif" alt="Spotify recently played card with Bocchi sitting on it" width="760" />
  </picture>
</p>

<p align="center">
  <a href="https://github.com/Jasonilization?tab=repositories">
    <img src="https://img.shields.io/badge/Explore_my_projects-175756?style=for-the-badge&logo=github&logoColor=white" alt="Explore my projects" />
  </a>
  <img src="https://komarev.com/ghpvc/?username=Jasonilization&style=for-the-badge&color=175756&label=PROFILE+VIEWS" alt="Profile views" />
</p>

## Projects

| Project | What it is |
| :--- | :--- |
| **[Playdock](https://github.com/Jasonilization/Playdock)** | A free Mac dashboard for Windows games running through Wine/Sikarugir — a native alternative to CrossOver. |
| **[Kindle Foundation Terminal](https://github.com/Jasonilization/kindle-foundation-terminal)** | An offline SCP Foundation archive for jailbroken Kindle Paperwhites: full EPUB articles, nested logs, O5 council material, and a one-file install. |
| **[Blocky](https://github.com/Jasonilization/blocky)** | A free Minecraft launcher for macOS with offline play, Fabric/Forge/NeoForge mods, shader packs, and a native SwiftUI window. |
| **[Bill Cipher Companion](https://github.com/Jasonilization/bill-cipher-companion)** | Sixteen animated desktop companions from Gravity Falls, Undertale, Deltarune, OneShot, and Hollow Knight. Native macOS, with an Electron port for Windows/Linux. |
| **[Mandelbrot Explorer](https://github.com/Jasonilization/mandelbrot-explorer)** | A fast local GPU-accelerated Mandelbrot explorer with hybrid precision and tile caching. |
| **[owo-ifier](https://github.com/Jasonilization/owo-ifier)** | owo-ifies your typing, system-wide — macOS, Windows & Linux. Passive listener, zero install, owoify-js canon. uwu. |
| **[Ghostbusters](https://github.com/Jasonilization/Ghostbusters)** | 👻 Menu bar app that finds, prevents and undoes the hidden `._` ghost files & `.DS_Store` macOS scatters onto exFAT/FAT32/NTFS/SMB drives. One Swift file, zero deps. |

<p align="center">
  <a href="https://github.com/Jasonilization?tab=repositories&sort=stargazers"><strong>Most of the other experiments are here →</strong></a>
</p>

<img align="right" src="./assets/question.gif" alt="Animated GIF" width="180" />

<sub>Click a project for the details — most of these started as prototypes that escaped.</sub>

<details>
<summary><b>Playdock</b> — Mac dashboard for Wine games · Swift/SwiftUI</summary>

<br />

My most-starred project. A native macOS dashboard for Windows games running through Wine/Sikarugir —basically "I already own these games, why do I need CrossOver?" energy.

<p align="center">
  <img src="./assets/project-subliminal.jpg" alt="Subliminal running on an M5 MacBook Air via Game Porting Toolkit, DLSS ultra quality with frame generation at epic/unreasonable settings" width="720" />
</p>

<p align="center">
  <sub><i>Subliminal</i> on an M5 base — epic/unreasonable preset, DLSS ultra quality + frame generation, ~55 FPS constant with an external fan (Game Porting Toolkit 4.0b3 overlay).</sub>
</p>

- **Status:** main project, still recent
- **Stack:** Swift/SwiftUI · Wine/Sikarugir
- **Repo:** [Playdock](https://github.com/Jasonilization/Playdock) · [Homebrew tap](https://github.com/Jasonilization/homebrew-playdock)

</details>

<details>
<summary><b>Kindle Foundation Terminal</b> — offline SCP archive on a jailbroken Kindle · Go</summary>

<br />

A one-file offline SCP Foundation archive for jailbroken Paperwhites: full EPUB articles, nested logs, and O5 council material, all readable without network.

<p align="center">
  <img src="./assets/project-kindle.jpg" alt="Kindle Foundation Terminal home screen on a Kindle" width="320" />
</p>

- **Status:** recent (Dec 9) and substantial
- **Stack:** Go · EPUB, offline on-device
- **Repo:** [kindle-foundation-terminal](https://github.com/Jasonilization/kindle-foundation-terminal)

</details>

<details>
<summary><b>Blocky</b> — Minecraft launcher for macOS · Swift/SwiftUI</summary>

<br />

Free Minecraft launcher: offline play, Fabric/Forge/NeoForge mods, shader packs, native SwiftUI window — no account required.

<p align="center">
  <img src="./assets/project-blocky.gif" alt="Blocky launcher with switchable backdrops" width="420" />
</p>

- **Status:** recent (Nov 13)
- **Stack:** Swift/SwiftUI
- **Repo:** [blocky](https://github.com/Jasonilization/blocky)

</details>

<details>
<summary><b>Bill Cipher Companion</b> — 16 animated desktop companions · Swift</summary>

<br />

Gravity Falls, Undertale, Deltarune, OneShot, and Hollow Knight characters living on your desktop. Native macOS app, with an Electron port for Windows/Linux.

<p align="center">
  <img src="./assets/project-bill-demo.gif" alt="Bill Cipher Companion animated demo" width="360" />
</p>

- **Status:** older favorite, very on-theme
- **Stack:** Swift (native macOS) · Electron port (Windows/Linux)
- **Repo:** [bill-cipher-companion](https://github.com/Jasonilization/bill-cipher-companion)

</details>

<details>
<summary><b>Mandelbrot Explorer</b> — GPU Mandelbrot explorer · Swift/OpenGL</summary>

<br />

Fast local GPU-accelerated Mandelbrot explorer with hybrid precision and tile caching. Zooming toward infinity is a valid reason to write software.

<p align="center">
  <img src="./assets/project-mandelbrot.gif" alt="Mandelbrot Explorer smooth zoom into detail, sped up" width="640" />
</p>

- **Status:** older favorite (3★)
- **Stack:** Swift · OpenGL (hybrid precision, tile caching)
- **Repo:** [mandelbrot-explorer](https://github.com/Jasonilization/mandelbrot-explorer)

</details>

<p align="center">
  <img src="./assets/ralsei-heal.gif" alt="Ralsei casting a golden heal" height="120" />
</p>

## Languages & tools I've poked at

These icons mean “I've built something with this,” not “please hire me because I’m fluent in all of it.” I tend to pick up a language when a project needs it, use it until the idea works, and then move on.

<p align="center">
  <img src="https://skillicons.dev/icons?i=swift,python,go,cpp,ts,js,linux,apple,git&theme=dark" alt="Swift, Python, Go, C++, TypeScript, JavaScript, Linux, Apple, and Git" />
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/github-contribution-grid-snake-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/github-contribution-grid-snake.svg" />
    <img alt="Animated snake eating Jasonilization's GitHub contributions" src="./assets/github-contribution-grid-snake.svg" width="100%" />
  </picture>
</p>

<!-- TODO: Add a "My Hyprland setup" section here once the Linux rice tour is recorded. -->

<p align="center">
  <img src="./assets/niko-fishing.gif" alt="Niko fishing above a quiet purple city in OneShot" width="900" />
</p>

<p align="center">
  <sub><a href="https://youtu.be/Is3lutAJ6tw">Pretty nice catch, huh…</a> — animation by <a href="https://www.youtube.com/@Avolicis">Avolicis</a></sub>
</p>

<p align="center">
  <img src="./assets/niko-window.gif" alt="Niko sitting beside a glowing window in OneShot" width="840" />
</p>

<p align="center">
  <sub><a href="https://youtu.be/rNN2TaSve9I">lofi niko/oneshot beats to relax to</a> — animation by <a href="https://www.youtube.com/@Avolicis">Avolicis</a></sub>
</p>

---

<p align="center">
  🎄 Merry Christmas 🎄
</p>

<p align="center">
  <img src="./assets/christmas-liminal.jpg" alt="Liminal atrium with lit Christmas trees" width="640" />
</p>

## Thanks for reading

<p align="center">
  That's it — go build something weird.
</p>

<p align="center">
  <sub>OneShot animations by <a href="https://www.youtube.com/@Avolicis">Avolicis</a>: <a href="https://youtu.be/Is3lutAJ6tw">fishing</a> · <a href="https://youtu.be/rNN2TaSve9I">lo-fi window</a>. <i>OneShot</i> by Future Cat · <a href="https://oneshot-game.com/">Official site</a>.<br />Transparent Ralsei heal sprite from <i>Deltarune</i> © Toby Fox. Bocchi sprite from <i>Bocchi the Rock!</i> © Hamaji Aki · Aniplex.</sub>
</p>

<p align="center">
  <img src="./assets/eye.gif" alt="An eye watching you" width="360" />
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/footer-wave.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/footer-wave-light.svg" />
    <img src="./assets/footer-wave.svg" alt="" width="1000" />
  </picture>
</p>
