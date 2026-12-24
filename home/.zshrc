export ZSH="${ZSH:-$HOME/.oh-my-zsh}"
ZSH_THEME="dracula/dracula"
plugins=(git zsh-autosuggestions)

fpath=("$HOME/.zsh/completions" $fpath)

# A persistent Herdr server can outlive the graphical login and give new panes
# stale environment variables. Recover the current graphical session.
if [[ -n "${HERDR_ENV:-}" ]] && command -v systemctl >/dev/null 2>&1; then
  while IFS='=' read -r key value; do
    case "$key" in
      DESKTOP_SESSION | DISPLAY | GDMSESSION | GNOME_DESKTOP_SESSION_ID | \
        SSH_AUTH_SOCK | WAYLAND_DISPLAY | XAUTHORITY | XDG_CURRENT_DESKTOP | \
        XDG_SESSION_DESKTOP | XDG_SESSION_TYPE)
        [[ -n "$value" ]] && export "$key=$value"
        ;;
    esac
  done < <(systemctl --user show-environment 2>/dev/null)
fi

# Prefer Home Manager's OpenSSH agent over GNOME keyring's (see home.nix).
# Keep a forwarded agent.
if [[ -z "${SSH_CONNECTION:-}" && -S "$XDG_RUNTIME_DIR/ssh-agent" ]]; then
  export SSH_AUTH_SOCK="$XDG_RUNTIME_DIR/ssh-agent"
fi

if [[ -r "$HOME/.nix-profile/etc/profile.d/hm-session-vars.sh" ]]; then
  source "$HOME/.nix-profile/etc/profile.d/hm-session-vars.sh"
fi

[[ -r "$HOME/.profile" ]] && source "$HOME/.profile"

if [[ -r "$ZSH/oh-my-zsh.sh" ]]; then
  source "$ZSH/oh-my-zsh.sh"
fi

[[ -r "${NVM_DIR:-$HOME/.nvm}/bash_completion" ]] && source "${NVM_DIR:-$HOME/.nvm}/bash_completion"

if [[ -r "$HOME/.bun/_bun" ]]; then
  source "$HOME/.bun/_bun"
fi

export BUN_INSTALL="${BUN_INSTALL:-$HOME/.bun}"

export PYENV_ROOT="${PYENV_ROOT:-$HOME/.pyenv}"

if command -v pyenv >/dev/null 2>&1; then
  eval "$(pyenv init -)"
fi

rehash

alias pvent='source .venv/bin/activate'
alias cc='claude --dangerously-skip-permissions --dangerously-allow-code-execution'
alias csl='cswap list'
alias css='cswap switch'

# Enable Claude Code function-hooks (Firstmate calm mode)
export CLAUDE_CODE_ENABLE_FUNCTION_HOOKS=1

# Pi
export PATH="/home/thanhbinh/.pi/agent/bin:$PATH"
