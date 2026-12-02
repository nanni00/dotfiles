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
