import argparse


def main():
    parser = argparse.ArgumentParser(
        description="CLI template for Web Security Capstone lab scripts"
    )
    parser.add_argument("--url", required=True, help="Target lab URL")
    parser.add_argument("--proxy", help="Optional proxy URL ^(e.g., http://127.0.0.1:8080^)")
    args = parser.parse_args()

    print(f"[*] Target URL: {args.url}")
    if args.proxy:
        print(f"[*] Proxy: {args.proxy}")


if __name__ == "__main__":
    main()
