#!/usr/bin/env python3
"""Print the Wi-Fi's one-line excuse for dropping the connection.

Construction: the router speaks for itself. A concrete, visual detail
(six hours of blinking amber) sets up a warning the owner misread as
decor, the 4K stream shows the warning being ignored, and the drop
is reframed as the router's deliberate, offended exit — with the
final twist that the router, not the owner, gets called dramatic.
"""

LINE = (
    "I blinked amber for six hours as a warning; you called it mood "
    "lighting, kept streaming in 4K, so I dropped you — and now I'm "
    "the dramatic one?"
)


def main() -> None:
    print(LINE)


if __name__ == "__main__":
    main()
