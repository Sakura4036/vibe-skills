#!/usr/bin/env bash
# Human-in-the-loop reproduction loop.
# Copy this file, edit the steps below, and run it.
# The agent runs the script; the user follows prompts in their terminal.
#
# Usage:
#   bash hitl-loop.template.sh
#
# Two helpers:
#   step "<instruction>"                    → wait for Enter
#   capture VAR "<question>" "<pattern>"    → accept a bounded observation
#
# At the end, captured values are printed as KEY=VALUE for the agent to parse.
#
# Choose patterns for known-safe observations, such as a fixed set of answers
# or a status code. Leave sign-in to the user as a `step`.

set -euo pipefail

step() {
  printf '\n>>> %s\n' "$1"
  read -rs -p "    [Enter when done] " _
}

capture() {
  local var="$1" question="$2" pattern="$3" answer
  printf '\n>>> %s\n' "$question"
  while true; do
    read -rs -p "    > " answer
    if [[ -t 0 ]]; then
      printf '\n'
    fi
    if [[ $answer =~ ^($pattern)$ ]]; then
      printf -v "$var" '%s' "$answer"
      return
    fi
    printf '    Enter only the requested value.\n'
  done
}

# --- edit below ---------------------------------------------------------

step "Open the app at http://localhost:3000 and sign in."

capture ERRORED "Click the 'Export' button. Did it throw an error? (y/n)" 'y|n'

capture HTTP_STATUS "Enter the HTTP status if visible, or 'none'." '[1-5][0-9]{2}|none'

# --- edit above ---------------------------------------------------------

printf '\n--- Captured ---\n'
printf 'ERRORED=%s\n' "$ERRORED"
printf 'HTTP_STATUS=%s\n' "$HTTP_STATUS"
