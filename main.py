import sys
from client.commands import list_files, get_file, upload_file, delete_file


def print_help():
    print("""
Usage:
  list
  get <hash>
  upload <file> <description>
  delete <hash>
""")


def main():
    if len(sys.argv) < 2:
        print_help()
        return

    cmd = sys.argv[1]

    if cmd == "list":
        list_files()

    elif cmd == "get" and len(sys.argv) == 3:
        get_file(sys.argv[2])

    elif cmd == "upload" and len(sys.argv) >= 4:
        upload_file(sys.argv[2], " ".join(sys.argv[3:]))

    elif cmd == "delete" and len(sys.argv) == 3:
        delete_file(sys.argv[2])

    else:
        print_help()


if __name__ == "__main__":
    main()
