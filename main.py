import os

LINE = (
    "I left early, then my cat claimed my shoes, the bus left ahead "
    "of schedule, and my calendar moved the meeting just to watch me sprint."
)


def emit() -> None:
    print(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    emit()
