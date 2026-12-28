Hi, I'm Karunya. I'm a second-year CS (AI & ML) student at GITAM in Hyderabad, and I freelance on the side, building AI agents and internal tools.

### Open source

13 fixes merged in 8 projects:

<table>
  <tr>
    <td width="64"><img src="https://avatars.githubusercontent.com/u/8897583?s=80&v=4" width="36" alt=""></td>
    <td><a href="https://github.com/pytest-dev/pytest"><b>pytest</b></a><br>Bad config values give a one-line error. <a href="https://github.com/pytest-dev/pytest/pull/15637"><img src="https://img.shields.io/github/pulls/detail/state/pytest-dev/pytest/15637?label=%2315637&style=flat-square" alt="#15637, merged" height="18"></a> <a href="https://github.com/pytest-dev/pytest/pull/15685">#15685</a></td>
  </tr>
  <tr>
    <td width="64"><img src="https://avatars.githubusercontent.com/u/293421?s=80&v=4" width="36" alt=""></td>
    <td><a href="https://github.com/metabrainz/picard"><b>MusicBrainz Picard</b></a><br>ID3 saves that crashed on bad LINK frames and some synced lyrics, a missing Delete shortcut, and clearer command-line help. <a href="https://github.com/metabrainz/picard/pull/3700"><img src="https://img.shields.io/github/pulls/detail/state/metabrainz/picard/3700?label=%233700&style=flat-square" alt="#3700, merged" height="18"></a> <a href="https://github.com/metabrainz/picard/pull/3707">#3707</a> <a href="https://github.com/metabrainz/picard/pull/3711">#3711</a> <a href="https://github.com/metabrainz/picard/pull/3727">#3727</a></td>
  </tr>
  <tr>
    <td width="64"><img src="https://avatars.githubusercontent.com/u/103419759?s=80&v=4" width="36" alt=""></td>
    <td><a href="https://github.com/arc53/DocsGPT"><b>DocsGPT</b></a><br>API spec imports that dropped form fields and shared parameters. <a href="https://github.com/arc53/DocsGPT/pull/3479">#3479</a></td>
  </tr>
  <tr>
    <td width="64"><img src="https://avatars.githubusercontent.com/u/230453?s=80&v=4" width="36" alt=""></td>
    <td><a href="https://github.com/ipython/ipython"><b>IPython</b></a><br>WebP detection and sizes in <code>display.Image</code>. <a href="https://github.com/ipython/ipython/commit/82ced9331a24c89ed368fc1ed2436993ecf16d9a">82ced93</a></td>
  </tr>
  <tr>
    <td width="64"><img src="https://avatars.githubusercontent.com/u/1091817?s=80&v=4" width="36" alt=""></td>
    <td><a href="https://github.com/git-cola/git-cola"><b>git-cola</b></a><br>Stale ahead/behind counts, and a silent failure when opening a repo. <a href="https://github.com/git-cola/git-cola/pull/1675">#1675</a> <a href="https://github.com/git-cola/git-cola/commit/d98335f219178ff65b79bee460f8ef01a574e2b3">d98335f</a></td>
  </tr>
</table>

Smaller ones in [coverage.py](https://github.com/coveragepy/coveragepy/pull/2452), [beets](https://github.com/beetbox/beets/pull/7274) and [ListenBrainz](https://github.com/metabrainz/listenbrainz-server/pull/4182).

In review, the big one: moving lyrics and other companion files along with their song in Picard ([#3713](https://github.com/metabrainz/picard/pull/3713)).

### Projects

**[spine](https://github.com/Karunya-Py/spine)** is an agent runtime in about 600 lines of Python. Frameworks hide the loop and I wanted to see every call the model makes, so I wrote my own. The repo has an invoice agent running on it, with local models through Ollama.

**[transformer-from-scratch](https://github.com/Karunya-Py/protein-transformer-from-scratch)** is a transformer in NumPy with the backward pass derived by hand. I trained it on 5,962 protein sequences on my laptop. It guesses 20.9% of hidden amino acids right; Meta's ESM-2 8M gets 29.5% on the same test. I started it to see if the attention maps find 3D contacts, and I haven't answered that yet.

**[IC Manage](https://karunya-py.github.io/#/ic-manage)** runs inventory, members and events for the build club at my college. The code is private.

Right now I'm building a small database in Rust, mostly to learn Rust.

### Stack

<p>
  <img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python" height="22">
  <img src="https://img.shields.io/badge/C-5C6BC0?style=flat-square&logo=c&logoColor=white" alt="C" height="22">
  <img src="https://img.shields.io/badge/Java-C74634?style=flat-square&logo=openjdk&logoColor=white" alt="Java" height="22">
  <img src="https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white" alt="FastAPI" height="22">
  <img src="https://img.shields.io/badge/PostgreSQL-4169E1?style=flat-square&logo=postgresql&logoColor=white" alt="PostgreSQL" height="22">
  <img src="https://img.shields.io/badge/PyTorch-EE4C2C?style=flat-square&logo=pytorch&logoColor=white" alt="PyTorch" height="22">
  <img src="https://img.shields.io/badge/NumPy-013243?style=flat-square&logo=numpy&logoColor=white" alt="NumPy" height="22">
  <img src="https://img.shields.io/badge/React-20232A?style=flat-square&logo=react&logoColor=white" alt="React" height="22">
</p>

### Contact

karunya.muddana@outlook.com, [LinkedIn](https://www.linkedin.com/in/karunya-muddana/), [my site](https://karunya-py.github.io). I also make [maths videos](https://www.youtube.com/@KarunyaMuddana).
