"""Wi-Fi dies: one funny sentence with the backup plan (max 240 chars).

Candidates drafted and hand-scored (scene / voice / twist, each 0-5):
1. "When the Wi-Fi dies completely, my backup plan is to read the router
   manual aloud to my houseplants until one of us feels connected again."
   scene 5, voice 4, twist 5.
2. "When the Wi-Fi dies, I put my phone in a drawer, make tea, and
   rediscover my family members by their first names."
   scene 4, voice 4, twist 4 -- strong runner-up.
3. "When the Wi-Fi dies, I hold a family meeting to decide whose fault it
   is, then we stare at the router like it owes us rent."
   scene 4, voice 3, twist 3.
4. "When the Wi-Fi dies, I knock on my neighbor's door holding a casserole
   and my laptop, in that order."
   scene 5, voice 3, twist 3.
5. "When the Wi-Fi dies, I finally open the 400 tabs I saved for later and
   read them like a novel."
   scene 3, voice 3, twist 3.
6. "When the Wi-Fi dies, I restart the router, wait thirty seconds, then
   restart my whole personality."
   scene 3, voice 4, twist 3.
7. "When the Wi-Fi dies, I practice my surprised face for the moment
   someone asks if I have been outside."
   scene 2, voice 3, twist 2.
8. "When the Wi-Fi dies, I talk to my cat until she starts answering in
   buffering noises."
   scene 4, voice 3, twist 3.

Winner: #1 -- a concrete, repeatable plan, and 'connected' lands the twist
in the final words. One sentence, no links or personal details.
Revision: added "one blinking light at a time" -- a concrete router image
that slows the reading ritual down and makes the scene visual before the
'connected' twist.
"""

import os

LINE = (
    "When the Wi-Fi dies completely, my backup plan is to read the router "
    "manual aloud to my houseplants, one blinking light at a time, until "
    "one of us feels connected again."
)


def main() -> None:
    assert 1 <= len(LINE) <= 240, f"line is {len(LINE)} chars, limit is 240"
    assert "\n" not in LINE and LINE.strip() == LINE
    assert LINE.endswith(".") and LINE.count(".") == 1, "must be one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
