import argparse
import requests


def main():
    parser = argparse.ArgumentParser(description="CLI template for Web Security Capstone lab scripts")
    parser.add_argument("--url", required=True, help="Target lab URL")
    parser.add_argument("--param", help="Query parameter name to test (e.g., id or user)")
    parser.add_argument("--payload", help="Payload value to send in --param")
    parser.add_argument("--proxy", help="Optional proxy URL (e.g., http://127.0.0.1:8080)")
    parser.add_argument("--timeout", type=float, default=10.0, help="Request timeout in seconds")
    args = parser.parse_args()
    proxies = {"http": args.proxy, "https": args.proxy} if args.proxy else None
    params = {args.param: args.payload} if args.param and args.payload is not None else None
    print(f"[*] Target URL: {args.url}")
    if params:
        print(f"[*] Params: {params}")
    if args.proxy:
        print(f"[*] Proxy: {args.proxy}")
    try:
        resp = requests.get(args.url, params=params, proxies=proxies, timeout=args.timeout)
        print(f"[+] Final URL: {resp.url}")
        print(f"[+] Status: {resp.status_code} / Bytes: {len(resp.content)}")
    except requests.RequestException as exc:
        print(f"[-] Request failed: {exc}")


if __name__ == "__main__":
    main()
