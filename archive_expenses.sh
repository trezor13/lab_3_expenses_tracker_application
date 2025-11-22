#!/usr/bin/env bash
# archive_expenses.sh
# Usage:
#   ./archive_expenses.sh archive <expense_file>
#   ./archive_expenses.sh search <YYYY-MM-DD>
#   ./archive_expenses.sh help

set -o errexit
set -o pipefail
set -o nounset

BASE_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ARCHIVES_DIR="$BASE_DIR/archives"
LOG_FILE="$BASE_DIR/archive_log.txt"

usage() {
  cat <<EOF
Usage:
  $0 archive <expense_file>
      Move an expense file (e.g. expenses_2024-11-07.txt) into archives/YYYY-MM-DD/ and log the action.

  $0 search <YYYY-MM-DD>
      Print the archived expense file for the given date if present.

  $0 help
      Show this help message.
EOF
}

is_valid_date() {
  # Simple YYYY-MM-DD validation
  [[ "$1" =~ ^[0-9]{4}-[0-9]{2}-[0-9]{2}$ ]]
}

log_action() {
  local status="$1"; shift
  local message="$*"
  printf "%s | %s | %s\n" "$(date '+%Y-%m-%d %H:%M:%S')" "$status" "$message" >> "$LOG_FILE"
}

do_archive() {
  local src="$1"
  if [ ! -f "$src" ]; then
    echo "Error: file does not exist: $src" >&2
    log_action "ERROR" "archive_failed source_missing: $src"
    return 1
  fi

  # Try to extract date from filename: expenses_YYYY-MM-DD.txt
  local base
  base=$(basename -- "$src")
  if [[ "$base" =~ expenses_([0-9]{4}-[0-9]{2}-[0-9]{2})\.txt$ ]]; then
    local date_part="${BASH_REMATCH[1]}"
  else
    # Ask user for date if not in filename
    read -r -p "Could not detect date from filename. Enter date (YYYY-MM-DD): " date_part
    if ! is_valid_date "$date_part"; then
      echo "Invalid date format." >&2
      log_action "ERROR" "archive_failed invalid_date: $src"
      return 1
    fi
  fi

  local dest_dir="$ARCHIVES_DIR/$date_part"
  mkdir -p -- "$dest_dir"

  local dest_path="$dest_dir/$base"
  if mv -- "$src" "$dest_path"; then
    echo "Archived $src -> $dest_path"
    log_action "OK" "archive $src -> $dest_path"
    return 0
  else
    echo "Failed to move $src to $dest_path" >&2
    log_action "ERROR" "archive_failed move_error: $src -> $dest_path"
    return 1
  fi
}

do_search() {
  local date_part="$1"
  if ! is_valid_date "$date_part"; then
    echo "Invalid date format: $date_part" >&2
    return 1
  fi

  local target_dir="$ARCHIVES_DIR/$date_part"
  if [ ! -d "$target_dir" ]; then
    echo "No archives found for date: $date_part" >&2
    return 1
  fi

  # look for files starting with expenses_DATE
  local pattern="expenses_${date_part}.txt"
  shopt -s nullglob 2>/dev/null || true
  local files=("$target_dir/$pattern")
  if [ ${#files[@]} -eq 0 ] || [ ! -e "${files[0]}" ]; then
    echo "No expense file found for date: $date_part" >&2
    return 1
  fi

  echo "--- Contents of ${files[0]} ---"
  cat -- "${files[0]}"
  echo "--- end ---"
  return 0
}

main() {
  if [ $# -lt 1 ]; then
    usage
    exit 1
  fi

  case "$1" in
    archive)
      if [ $# -ne 2 ]; then
        echo "archive requires an expense file path." >&2
        usage
        exit 1
      fi
      do_archive "$2"
      ;;
    search)
      if [ $# -ne 2 ]; then
        echo "search requires a date argument (YYYY-MM-DD)." >&2
        usage
        exit 1
      fi
      do_search "$2"
      ;;
    help|-h|--help)
      usage
      ;;
    *)
      echo "Unknown command: $1" >&2
      usage
      exit 1
      ;;
  esac
}

main "$@"
