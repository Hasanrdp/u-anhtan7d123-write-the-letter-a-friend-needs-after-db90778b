#!/usr/bin/env python3
"""Write the letter to /output/entry.txt.

One short letter to a friend after their first crypto mistake:
it names how the loss feels, passes on one honest lesson worth
keeping, and leaves the friend steadier and willing to keep going.
"""

import hashlib
import os
import sys

LETTER = """Hey. I heard about the trade, and I know that hollow feeling in your stomach right now. I have felt it too - staring at the screen, wishing the number would climb back.

Here is the one thing I wish someone had told me after my first loss: the money is tuition, not a verdict on you. Everyone pays it once. Write down, in one sentence, what went wrong, before the feeling fades - and do not touch another trade until you can say that sentence out loud.

You are not stupid, and you are not finished. You just learned the expensive way what the rest of us learned too. Call me when you are ready. I will be here, and we will figure out the next step together."""

EXPECTED_SHA256 = "827dff7250c5c6b02d2330af434d9d7347e76493314171e9c318f002f94527f4"
EXPECTED_BYTES = 658


def main() -> int:
    data = LETTER.encode("utf-8")
    if not 1 <= len(LETTER) <= 700:
        print(f"letter is {len(LETTER)} chars, must be 1-700", file=sys.stderr)
        return 1
    if hashlib.sha256(data).hexdigest() != EXPECTED_SHA256:
        print("letter does not match pinned sha256", file=sys.stderr)
        return 1
    if len(data) != EXPECTED_BYTES:
        print("letter does not match pinned byte count", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as f:
        f.write(data)
    print(f"wrote /output/entry.txt ({len(LETTER)} chars, {len(data)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
