path_prepend() {
    case ":${PATH-}:" in
        *":$1:"*) ;;
        *) PATH="$1${PATH:+:$PATH}" ;;
    esac
}

path_append() {
    case ":${PATH-}:" in
        *":$1:"*) ;;
        *) PATH="${PATH:+$PATH:}$1" ;;
    esac
}

[ -r "$HOME/.cargo/env" ] && . "$HOME/.cargo/env"
[ -d "$HOME/.nix-profile/bin" ] && path_prepend "$HOME/.nix-profile/bin"

# Load nvm after Nix so agent CLIs use its writable npm prefix.
if [ -n "${BASH_VERSION:-}${ZSH_VERSION:-}" ] && [ -r "$HOME/.nvm/nvm.sh" ]; then
    export NVM_DIR="$HOME/.nvm"
    . "$NVM_DIR/nvm.sh"
    if [ -s .nvmrc ]; then
        nvm use --silent >/dev/null 2>&1
    else
        nvm use --silent node >/dev/null 2>&1
    fi
fi

PYENV_ROOT=${PYENV_ROOT:-$HOME/.pyenv}
export PYENV_ROOT
[ -d "$PYENV_ROOT/bin" ] && path_prepend "$PYENV_ROOT/bin"

GOPATH=${GOPATH:-$HOME/go}
export GOPATH
[ -d "$GOPATH/bin" ] && path_prepend "$GOPATH/bin"

BUN_INSTALL=${BUN_INSTALL:-$HOME/.bun}
export BUN_INSTALL
[ -d "$BUN_INSTALL/bin" ] && path_prepend "$BUN_INSTALL/bin"
[ -d "$HOME/.opencode/bin" ] && path_prepend "$HOME/.opencode/bin"
[ -d "$HOME/.local/bin" ] && path_prepend "$HOME/.local/bin"
[ -d /usr/local/go/bin ] && path_append /usr/local/go/bin

export PATH
unset -f path_prepend path_append
