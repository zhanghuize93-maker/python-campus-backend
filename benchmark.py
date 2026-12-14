"""针对本机服务的并发冒烟测试，每次请求新建 HTTP 连接。"""
import argparse
from concurrent.futures import ThreadPoolExecutor
from http.client import HTTPConnection, HTTPException
from math import ceil
from time import perf_counter


def request(port, path):
    start = perf_counter()
    conn = HTTPConnection("127.0.0.1", port, timeout=5)
    try:
        conn.request("GET", path)
        response = conn.getresponse()
        body = response.read()
        if response.status == 200 and body:
            return 1000 * (perf_counter() - start)
    except (OSError, HTTPException):
        return None
    finally:
        conn.close()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--port", type=int, default=8000)
    parser.add_argument("--path", choices=("/", "/health"), default="/")
    parser.add_argument("-n", type=int, default=300)
    parser.add_argument("-c", type=int, default=12)
    args = parser.parse_args()
    if not 1 <= args.c <= 64 or not 1 <= args.n <= 50000:
        parser.error("需要 1–64 个线程及 1–50000 次请求")
    if request(args.port, args.path) is None:
        parser.error("预热失败，请检查服务端口和依赖")
    start = perf_counter()
    with ThreadPoolExecutor(args.c) as pool:
        samples = list(pool.map(lambda _: request(args.port, args.path), range(args.n)))
    elapsed = perf_counter() - start
    ok = sorted(ms for ms in samples if ms is not None)
    print(f"{args.path} n={args.n} c={args.c} failed={args.n-len(ok)} ok/s={len(ok)/elapsed:.1f}")
    if ok:
        for percentile in (50, 95, 99):
            print(f"p{percentile}={ok[ceil(percentile * len(ok) / 100) - 1]:.2f}ms")
    return int(len(ok) != args.n)


if __name__ == "__main__":
    raise SystemExit(main())
