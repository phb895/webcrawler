import sys

def argument_check():
    if len(sys.argv) < 2:
        print("no website provided")
        sys.exit("no website provided")
    if len(sys.argv) > 2:
        print("too many arguments provided")
        sys.exit("too many arguments provided")
    else:
        print(f"starting crawl of: {sys.argv[1]}")


def main() -> None:
    argument_check()




if __name__ == "__main__":
    main()
