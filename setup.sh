#!/bin/bash

set -euo pipefail

DOT_LOCAL="$HOME/.local"
ZSHENV="$HOME/.zshenv"
ZDOTDIR="$HOME/.config/zsh"
ZSH_CUSTOM="${ZSH_CUSTOM:-$HOME/.oh-my-zsh/custom}"

CODEX_SKILLS_REPO="K-Dense-AI/scientific-agent-skills"
CODEX_SKILLS=(
  # Scientific Packages
  # Data Analysis & Visualization
  matplotlib
  networkx
  polars

  # Scientific Thinking & Analysis
  # Analysis & Methodology
  scientific-visualization
  statistical-analysis
  scientific-critical-thinking
  literature-review
  scientific-writing
  scientific-brainstorming
  peer-review
  experimental-design

)

usage() {
  cat <<EOF
Usage: ./setup.sh <command> [target] [option]

Commands:
  stow
  select zsh
  install oh-my-zsh
  install oh-my-zsh plugins
  install codex
  install codex skills
  install uv
  update uv
  update npm
  update codex
  update codex skills
  show codex skills
  help
EOF
}

invalid_command() {
  echo "Invalid or incomplete command: $*" >&2
  usage >&2
  exit 1
}

# Validate the full command before running any setup actions.
case "${1:-}" in
stow)
  [ "$#" -eq 1 ] || invalid_command "$@"
  task="stow"
  ;;
select)
  [ "$#" -eq 2 ] && [ "$2" = zsh ] || invalid_command "$@"
  task="select-zsh"
  ;;
install)
  case "${2:-}" in
  oh-my-zsh)
    if [ "$#" -eq 2 ]; then
      task="install-oh-my-zsh"
    elif [ "$#" -eq 3 ] && [ "$3" = plugins ]; then
      task="install-oh-my-zsh-plugins"
    else
      invalid_command "$@"
    fi
    ;;
  codex)
    if [ "$#" -eq 2 ]; then
      task="install-codex"
    elif [ "$#" -eq 3 ] && [ "$3" = skills ]; then
      task="install-codex-skills"
    else
      invalid_command "$@"
    fi
    ;;
  uv)
    [ "$#" -eq 2 ] || invalid_command "$@"
    task="install-$2"
    ;;
  *) invalid_command "$@" ;;
  esac
  ;;
update)
  case "${2:-}" in
  codex)
    if [ "$#" -eq 2 ]; then
      task="update-codex"
    elif [ "$#" -eq 3 ] && [ "$3" = skills ]; then
      task="update-codex-skills"
    else
      invalid_command "$@"
    fi
    ;;
  uv | npm)
    [ "$#" -eq 2 ] || invalid_command "$@"
    task="update-$2"
    ;;
  *) invalid_command "$@" ;;
  esac
  ;;
show)
  [ "$#" -eq 3 ] && [ "$2" = codex ] && [ "$3" = skills ] || invalid_command "$@"
  printf 'Default Codex skills from %s:\n' "$CODEX_SKILLS_REPO"
  printf '  %s\n' "${CODEX_SKILLS[@]}"
  exit 0
  ;;
"" | help | -h | --help)
  [ "$#" -le 1 ] || invalid_command "$@"
  # An explicit empty argument is not a command.
  [ "$#" -eq 0 ] || [ -n "$1" ] || invalid_command "$@"
  usage
  exit 0
  ;;
*) invalid_command "$@" ;;
esac

require_command() {
  if ! command -v "$1" >/dev/null 2>&1; then
    echo "$1 is required. $2" >&2
    exit 1
  fi
}

add_zshenv_export() {
  local name="$1"
  local value="$2"

  touch "$ZSHENV"
  if grep -qE "^export[[:space:]]+$name=" "$ZSHENV"; then
    echo "$name already exists in $ZSHENV; leaving it unchanged."
  else
    printf 'export %s=%q\n' "$name" "$value" >>"$ZSHENV"
    echo "Added $name to $ZSHENV."
  fi
}

mkdir -p "$DOT_LOCAL"

case "$task" in
stow)
  stow -t "$HOME" .
  ;;
select-zsh)
  if command -v zsh >/dev/null 2>&1; then
    echo "zsh found; setting it as the default shell..."
    chsh -s "$(command -v zsh)"
    echo "Shell changed to zsh."
    add_zshenv_export "ZDOTDIR" "$ZDOTDIR"
  else
    echo "zsh not found; keeping current shell: ${SHELL:-unknown}"
  fi
  ;;
install-oh-my-zsh)
  echo "Create $ZSHENV first if you want this repo's zsh config to load by default."
  sh -c "$(curl -fsSL https://raw.githubusercontent.com/ohmyzsh/ohmyzsh/master/tools/install.sh)"
  ;;
install-oh-my-zsh-plugins)
  mkdir -p "$ZSH_CUSTOM/plugins"
  git clone https://github.com/zsh-users/zsh-autosuggestions.git "$ZSH_CUSTOM/plugins/zsh-autosuggestions"
  git clone https://github.com/zsh-users/zsh-syntax-highlighting.git "$ZSH_CUSTOM/plugins/zsh-syntax-highlighting"
  ;;
install-codex | update-codex)
  if [ "$task" = update-codex ]; then
    require_command codex "Run ./setup.sh install codex first."
  fi
  if ! command -v curl >/dev/null 2>&1; then
    echo "curl is required to install Codex CLI. Install curl and rerun this task." >&2
    exit 1
  fi
  curl -fsSL https://chatgpt.com/codex/install.sh | sh
  ;;
install-codex-skills)
  if ! command -v npx >/dev/null 2>&1; then
    echo "npx is required to install Codex skills. Install Node.js/npm and rerun this task." >&2
    exit 1
  fi
  skill_args=()
  for skill in "${CODEX_SKILLS[@]}"; do
    skill_args+=(--skill "$skill")
  done
  npx --yes skills add "$CODEX_SKILLS_REPO" -g -a codex "${skill_args[@]}" --yes
  ;;
update-codex-skills)
  require_command npx "Install Node.js/npm and rerun this task."
  npx --yes skills update "${CODEX_SKILLS[@]}" -g --yes
  ;;
update-uv)
  require_command uv "Run ./setup.sh install uv first."
  uv self update
  ;;
update-npm)
  require_command npm "Install Node.js/npm and rerun this task."
  npm install -g npm@latest
  ;;
install-uv)
  if ! command -v curl >/dev/null 2>&1; then
    echo "curl is required to install uv. Install curl and rerun this task." >&2
    exit 1
  fi
  curl -fsSL https://astral.sh/uv/install.sh | sh
  ;;
esac
