#!/usr/bin/env bash
# useful_bashrc_snippets.sh - source or copy into ~/.bashrc
# Linux productivity shortcuts (no security tooling).

# Safer file ops
alias rm='rm -i'
alias cp='cp -i'
alias mv='mv -i'

# Navigation
alias ..='cd ..'
alias ...='cd ../..'
alias ll='ls -lah'
alias lt='ls -lah --sort=time'

# Git quick
alias gs='git status -sb'
alias gl='git log --oneline --graph --decorate -20'

# System
alias ports='ss -tulpn'
alias mem='free -h'
alias disk='df -hT'

# Extract common archives
extract() {
  if [ -f "$1" ]; then
    case "$1" in
      *.tar.bz2) tar xjf "$1" ;;
      *.tar.gz)  tar xzf "$1" ;;
      *.tar.xz)  tar xJf "$1" ;;
      *.zip)     unzip "$1" ;;
      *.7z)      7z x "$1" ;;
      *) echo "don't know how to extract '$1'" ;;
    esac
  else
    echo "'$1' is not a file"
  fi
}

# Make dir and enter
mkcd() { mkdir -p "$1" && cd "$1"; }
