#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
MCP_ROOT="$(cd "${SCRIPT_DIR}/.." && pwd)"

print_error() {
  printf "Error: %s\n" "$1" >&2
}

print_info() {
  printf "%s\n" "$1"
}

require_python() {
  if ! command -v python3 >/dev/null 2>&1; then
    print_error "python3 was not found. Install Python 3.10+ and rerun this script."
    exit 1
  fi

  local version
  version="$(python3 --version 2>&1 | awk '{print $2}')"

  if ! python3 - <<'PY'
import sys
raise SystemExit(0 if sys.version_info >= (3, 10) else 1)
PY
  then
    print_error "Python ${version} detected. Python 3.10+ is required."
    exit 1
  fi

  print_info "Python ${version} detected."
}

install_server() {
  cd "${MCP_ROOT}"

  if command -v uv >/dev/null 2>&1; then
    print_info "Detected uv. Installing with: uv pip install -e ."
    uv pip install -e .
  else
    print_info "uv not found. Installing with: pip install -e ."
    python3 -m pip install -e .
  fi
}

verify_install() {
  if ! command -v ai-pm-toolkit-mcp >/dev/null 2>&1; then
    print_error "Install completed but ai-pm-toolkit-mcp is not on PATH."
    print_error "If you installed into a virtual environment, use that binary path in your MCP config."
    exit 1
  fi

  if ! ai-pm-toolkit-mcp --help >/dev/null 2>&1; then
    print_error "ai-pm-toolkit-mcp exists on PATH but did not pass --help check."
    exit 1
  fi

  print_info "Install verified: ai-pm-toolkit-mcp responds successfully."
}

print_config() {
  local command_path
  command_path="$(command -v ai-pm-toolkit-mcp)"

  print_info ""
  print_info "Connect the server to your tool:"
  print_info ""
  print_info "Claude Code:"
  print_info "  claude mcp add --scope user ai-pm-toolkit -- ${command_path}"
  print_info ""
  print_info "Codex (also used by the ChatGPT desktop app):"
  print_info "  codex mcp add ai-pm-toolkit -- ${command_path}"
  print_info ""
  print_info "Claude desktop app: add this to claude_desktop_config.json"
  print_info "(Settings > Developer > Edit Config), then restart the app:"
  printf '{\n  "mcpServers": {\n    "ai-pm-toolkit": {\n      "command": "%s"\n    }\n  }\n}\n' "${command_path}"
}

print_next_steps() {
  print_info ""
  print_info "Then ask your agent: \"List what the AI PM Toolkit offers.\""
  print_info "It should call the list_toolkit tool and show the toolkit's skills and prompts."
}

main() {
  require_python
  install_server
  verify_install
  print_config
  print_next_steps
}

main "$@"
