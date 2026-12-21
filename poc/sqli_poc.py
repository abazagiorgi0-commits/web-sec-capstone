import argparse
import requests

def parse_cookies(raw: str) -> dict[str, str]:
    cookies = {}
    for part in raw.split(';'):
        part = part.strip()
        if '=' in part:
            k, v = part.split('=', 1)
            cookies[k.strip()] = v.strip()
    return cookies

def main() -> int:
    parser = argparse.ArgumentParser(description='SQLi PoC verifier with session/marker checks')
    parser.add_argument('--url', required=True, help='Target lab URL')
    parser.add_argument('--param', required=True, help='Query parameter name')
    parser.add_argument('--payload', required=True, help='SQLi payload to test')
    parser.add_argument('--baseline-value', default='', help='Optional normal value for comparison')
    parser.add_argument('--marker', default='', help='Expected indicator in vulnerable response')
    parser.add_argument('--cookie', default='', help='Raw Cookie header (e.g. session=abc; csrftoken=xyz)')
    parser.add_argument('--csrf-token', default='', help='Optional CSRF token header/param')
    parser.add_argument('--proxy', default='', help='Optional proxy URL')
    parser.add_argument('--timeout', type=float, default=10.0)
    args = parser.parse_args()

    session = requests.Session()
    session.headers.update({'User-Agent': 'capstone-sqli-poc/1.0'})
    if args.cookie:
        session.cookies.update(parse_cookies(args.cookie))
    if args.csrf_token:
        session.headers['X-CSRF-Token'] = args.csrf_token
    proxies = {'http': args.proxy, 'https': args.proxy} if args.proxy else None

    baseline_len = None
    if args.baseline_value:
        b_resp = session.get(args.url, params={args.param: args.baseline_value}, proxies=proxies, timeout=args.timeout)
        baseline_len = len(b_resp.content)

    resp = session.get(args.url, params={args.param: args.payload}, proxies=proxies, timeout=args.timeout)
    body = resp.text
    confirmed = resp.status_code == 200 and (
        (args.marker and args.marker in body)
        or (baseline_len is not None and abs(len(resp.content) - baseline_len) > 0)
    )
    print(f'STATUS={resp.status_code} BYTES={len(resp.content)} BASELINE_BYTES={baseline_len}')
    print('RESULT: VULNERABLE (SQLi indicator matched)' if confirmed else 'RESULT: NOT_CONFIRMED')
    return 0 if confirmed else 1

if __name__ == '__main__':
    raise SystemExit(main())
