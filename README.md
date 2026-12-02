# Dotfiles

Use the standard-library Python CLI (Python 3.10+):

```sh
./setup.py --help
./setup.py codex --help
./setup.py oh-my-zsh --help
./setup.py agent skills --help
```

Help lists the choices at the current command level. For example:

```sh
./setup.py uv install
./setup.py npm update
./setup.py nvm install
./setup.py npm install
./setup.py nvm update
./setup.py nvm uninstall
./setup.py zsh select
./setup.py oh-my-zsh install
./setup.py oh-my-zsh plugins install
./setup.py agent skills show
./setup.py agent skills install
./setup.py agent skills update
./setup.py agent context7 install
./setup.py agent context7 uninstall
```

Skills use the shared global directory `~/.agents/skills/`, with Codex as the
installation target. Edit `AGENT_SKILLS` in `setup.py` to change the default list.

Context7 setup targets Codex and guides authentication interactively through `npx`.

NVM uses `NVM_DIR` when set, otherwise `~/.config/nvm`, matching this repo's zsh
profile. Install/update use the official installer at `NVM_VERSION` in `setup.py`
without modifying shell profiles. With a custom directory, adjust your shell's
NVM initialization accordingly. Uninstall asks for confirmation and removes the
NVM directory, including its Node versions and global packages; the guarded zsh
initialization stays in place. Start a new login shell after installation or removal.

`npm install` requires NVM and installs Node.js LTS with its bundled npm.
`npm update` updates npm itself for the currently active Node.js installation.
