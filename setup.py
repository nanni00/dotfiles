#!/usr/bin/env python3
"""Manage dotfiles and development tools with Python 3.10+ (standard library only)."""

import argparse
import os
import re
import shlex
import shutil
import subprocess
import sys
from pathlib import Path

AGENT_SKILLS_REPO = "K-Dense-AI/scientific-agent-skills"
NVM_VERSION = "v0.41.0"
AGENT_SKILLS = (
    # Scientific Packages / Data Analysis & Visualization
    "matplotlib",
    "networkx",
    "polars",
    # Scientific Thinking & Analysis / Analysis & Methodology
    "scientific-visualization",
    "statistical-analysis",
    "scientific-critical-thinking",
    "literature-review",
    "scientific-writing",
    "scientific-brainstorming",
    "peer-review",
    "experimental-design",
)


def require_command(name: str) -> str:
    executable = shutil.which(name)
    if executable is None:
        raise RuntimeError(f"{name} is required. Install it and rerun this command.")
    return executable


def run(*args: str) -> None:
    subprocess.run(args, check=True)


def run_installer(
    url: str, *, shell: str = "sh", env: dict[str, str] | None = None
) -> None:
    curl = require_command("curl")
    shell = require_command(shell)
    script = subprocess.run(
        [curl, "-fsSL", url], check=True, stdout=subprocess.PIPE, text=True
    ).stdout
    subprocess.run([shell], input=script, text=True, check=True, env=env)


def stow() -> None:
    run(require_command("stow"), "-t", str(Path.home()), ".")


def select_zsh() -> None:
    shell = require_command("zsh")
    run(require_command("chsh"), "-s", shell)
    zshenv = Path.home() / ".zshenv"
    content = zshenv.read_text() if zshenv.exists() else ""
    if re.search(r"^export\s+ZDOTDIR=", content, re.MULTILINE):
        print(f"ZDOTDIR already exists in {zshenv}; leaving it unchanged.")
    else:
        value = shlex.quote(str(Path.home() / ".config" / "zsh"))
        with zshenv.open("a") as stream:
            if content and not content.endswith("\n"):
                stream.write("\n")
            stream.write(f"export ZDOTDIR={value}\n")
        print(f"Added ZDOTDIR to {zshenv}.")


def install_oh_my_zsh() -> None:
    print("Create ~/.zshenv first to load this repo's zsh configuration.", flush=True)
    run_installer(
        "https://raw.githubusercontent.com/ohmyzsh/ohmyzsh/master/tools/install.sh"
    )


def install_oh_my_zsh_plugins() -> None:
    git = require_command("git")
    custom = Path(os.environ.get("ZSH_CUSTOM") or Path.home() / ".oh-my-zsh/custom")
    plugins = custom / "plugins"
    plugins.mkdir(parents=True, exist_ok=True)
    for owner, name in (
        ("zsh-users", "zsh-autosuggestions"),
        ("zsh-users", "zsh-syntax-highlighting"),
        ("marlonrichert", "zsh-autocomplete"),
    ):
        if (plugins / name / f"{name}.plugin.zsh").is_file():
            print(f"{name} is already installed in {plugins / name}; skipping.")
            continue
        run(
            git,
            "clone",
            f"https://github.com/{owner}/{name}.git",
            str(plugins / name),
        )


def install_codex() -> None:
    run_installer("https://chatgpt.com/codex/install.sh")


def update_codex() -> None:
    require_command("codex")
    install_codex()


def install_uv() -> None:
    run_installer("https://astral.sh/uv/install.sh")


def update_uv() -> None:
    run(require_command("uv"), "self", "update")


def install_npm() -> None:
    directory = nvm_directory()
    if not (directory / "nvm.sh").is_file():
        raise RuntimeError("NVM is not installed. Run ./setup.py nvm install first.")
    subprocess.run(
        [
            require_command("bash"),
            "-c",
            'set -e; . "$NVM_DIR/nvm.sh" --no-use; nvm install --lts',
        ],
        env=dict(os.environ, NVM_DIR=str(directory)),
        check=True,
    )
    print("Node.js LTS and npm installed. Open a new login shell to load them.")


def update_npm() -> None:
    run(require_command("npm"), "install", "-g", "npm@latest")


def nvm_directory() -> Path:
    directory = Path(
        os.environ.get("NVM_DIR") or Path.home() / ".config/nvm"
    ).expanduser()
    resolved = directory.resolve()
    home = Path.home().resolve()
    repo = Path(__file__).resolve().parent
    if directory.is_symlink() or resolved in {
        home,
        home / ".config",
        *home.parents,
        repo,
        *repo.parents,
    }:
        raise RuntimeError(f"Refusing unsafe NVM directory: {directory}")
    return resolved


def install_nvm() -> None:
    directory = nvm_directory()
    directory.mkdir(parents=True, exist_ok=True)
    env = dict(os.environ, NVM_DIR=str(directory), PROFILE="/dev/null")
    run_installer(
        f"https://raw.githubusercontent.com/nvm-sh/nvm/{NVM_VERSION}/install.sh",
        shell="bash",
        env=env,
    )
    print(f"NVM installed in {directory}. Open a new login shell to load it.")


def update_nvm() -> None:
    if not (nvm_directory() / "nvm.sh").is_file():
        raise RuntimeError("NVM is not installed. Run ./setup.py nvm install first.")
    install_nvm()


def uninstall_nvm() -> None:
    directory = nvm_directory()
    if not directory.exists():
        print(f"NVM is not installed in {directory}.")
        return
    if not (directory / "nvm.sh").is_file():
        raise RuntimeError(f"Refusing to remove {directory}: nvm.sh is missing.")
    try:
        answer = input(
            f"Remove {directory}, including all NVM-managed Node versions and global packages? [y/N] "
        )
    except EOFError:
        answer = ""
    if answer.strip().lower() not in {"y", "yes"}:
        print("Uninstall cancelled.")
        return
    shutil.rmtree(directory)
    print("NVM removed. Open a new login shell to clear the loaded NVM functions.")


def install_context7() -> None:
    run(require_command("npx"), "--yes", "ctx7", "setup", "--codex")


def uninstall_context7() -> None:
    run(require_command("npx"), "--yes", "ctx7", "remove", "--codex")


def install_skills() -> None:
    args = [
        require_command("npx"),
        "--yes",
        "skills",
        "add",
        AGENT_SKILLS_REPO,
        "-g",
        "-a",
        "codex",
    ]
    for skill in AGENT_SKILLS:
        args.extend(["--skill", skill])
    run(*args, "--yes")


def update_skills() -> None:
    run(
        require_command("npx"),
        "--yes",
        "skills",
        "update",
        *AGENT_SKILLS,
        "-g",
        "--yes",
    )


def show_skills() -> None:
    print(f"Default agent skills from {AGENT_SKILLS_REPO}:")
    for skill in AGENT_SKILLS:
        print(f"  {skill}")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Manage dotfiles and development tools."
    )
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser(
        "stow", help="Link dotfiles into your home directory."
    ).set_defaults(action=stow)

    zsh = commands.add_parser("zsh", help="Manage the default shell.")
    shell_actions = zsh.add_subparsers(dest="operation", required=True)
    shell_actions.add_parser(
        "select", help="Set zsh as the default shell."
    ).set_defaults(action=select_zsh)

    oh_my_zsh = commands.add_parser(
        "oh-my-zsh", help="Manage Oh My Zsh and its plugins."
    )
    zsh_actions = oh_my_zsh.add_subparsers(dest="operation", required=True)
    zsh_actions.add_parser("install", help="Install Oh My Zsh.").set_defaults(
        action=install_oh_my_zsh
    )
    plugins = zsh_actions.add_parser("plugins", help="Manage zsh plugins.")
    plugin_actions = plugins.add_subparsers(dest="plugin_operation", required=True)
    plugin_actions.add_parser("install", help="Install zsh plugins.").set_defaults(
        action=install_oh_my_zsh_plugins
    )

    for name, description, actions in (
        (
            "codex",
            "Manage Codex CLI.",
            (("install", install_codex), ("update", update_codex)),
        ),
        ("uv", "Manage uv.", (("install", install_uv), ("update", update_uv))),
        (
            "npm",
            "Install npm with Node.js LTS, or update npm itself.",
            (("install", install_npm), ("update", update_npm)),
        ),
        (
            "nvm",
            "Manage Node Version Manager.",
            (
                ("install", install_nvm),
                ("update", update_nvm),
                ("uninstall", uninstall_nvm),
            ),
        ),
    ):
        tool = commands.add_parser(name, help=description)
        tool_actions = tool.add_subparsers(dest="operation", required=True)
        for operation, action in actions:
            tool_actions.add_parser(
                operation,
                help=(
                    "Install Node.js LTS and bundled npm through NVM."
                    if name == "npm" and operation == "install"
                    else f"{operation.capitalize()} {name}."
                ),
            ).set_defaults(action=action)

    agent = commands.add_parser("agent", help="Manage shared agent resources.")
    resources = agent.add_subparsers(dest="resource", required=True)
    skills = resources.add_parser("skills", help="Manage the default skills.")
    skill_actions = skills.add_subparsers(dest="operation", required=True)
    for name, description, action in (
        ("install", "Install the default skills globally.", install_skills),
        ("update", "Update the configured global skills.", update_skills),
        ("show", "Show the default skills list.", show_skills),
    ):
        skill_actions.add_parser(name, help=description).set_defaults(action=action)

    context7 = resources.add_parser("context7", help="Manage Context7 targeting Codex.")
    context7_actions = context7.add_subparsers(dest="operation", required=True)
    context7_actions.add_parser(
        "install",
        help="Install and configure Context7 targeting Codex.",
        description="Install Context7 targeting Codex, with interactive authentication.",
    ).set_defaults(action=install_context7)
    context7_actions.add_parser(
        "uninstall",
        help="Remove Context7 setup targeting Codex.",
        description="Remove Context7's MCP/CLI setup, rules, and skills for Codex.",
    ).set_defaults(action=uninstall_context7)

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    arguments = sys.argv[1:] if argv is None else argv
    if not arguments:
        parser.print_help()
        return 0
    args = parser.parse_args(["--help"] if arguments == ["help"] else arguments)
    try:
        args.action()
    except subprocess.CalledProcessError as error:
        print(f"Error: command failed (exit {error.returncode}).", file=sys.stderr)
        return error.returncode if error.returncode > 0 else 1
    except (OSError, RuntimeError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
