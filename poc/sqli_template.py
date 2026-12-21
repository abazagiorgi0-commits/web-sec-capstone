import argparse
import requests


def main():
    parser = argparse.ArgumentParser(description="CLI template for Web Security Capstone lab scripts")
    parser.add_argument("--url", required=True, help="Target lab URL")
    parser.add_argument("--proxy", help="Optional proxy URL (e.g., http://127.0.0.1:8080)")
    parser.add_argument("--timeout", type=float, default=10.0, help="Request timeout in seconds")
    args = parser.parse_args()
    proxies = {"http": args.proxy, "https": args.proxy} if args.proxy else None
    print(f"[*] Target URL: {args.url}")
    if args.proxy:
        print(f"[*] Proxy: {args.proxy}")
    try:
        resp = requests.get(args.url, proxies=proxies, timeout=args.timeout)
        print(f"[+] Status: {resp.status_code} / Bytes: {len(resp.content)}")
    except requests.RequestException as exc:
        print(f"[-] Request failed: {exc}")


if __name__ == "__main__":
    main()
