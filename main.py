"""Self-Incriminating Bug Line entry.

Subject line where the reporter deleted the prod users table at
3:12 AM; Priya restored 41,208 rows and revoked access.
The entry text below is printed verbatim.
"""

ENTRY = "URGENT: login broken since I deleted the prod users table at 3:12 AM to 'test backups'; Priya restored 41,208 rows and revoked my access."


def main() -> None:
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY)
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
