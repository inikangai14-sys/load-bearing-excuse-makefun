import os

LINE = (
    "My 'temporary' retry loop is checkout's only rate limiter: "
    "pull it and we DDoS our own payments API at 40 requests a second."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
