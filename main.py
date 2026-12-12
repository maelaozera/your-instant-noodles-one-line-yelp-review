"""Write a one-line Yelp review from inside the noodle packet.

The review is told in first person by the noodles themselves: boiled
in the small hours instead of letting their owner sleep, they rate
the life choices on display the way a diner rates a restaurant.
The gate allows a single UTF-8 line of 1-199 characters, so the
star rating is woven into the opening words rather than appended
as a separate score, and the final clause lands the verdict.
"""

import os


def build_review():
    rating = "★★☆☆☆ "
    opening = "I was boiled at 2:17 a.m. in a measuring cup "
    kitchen = "because every bowl is 'soaking,' "
    scene = "then eaten over 47 open tabs "
    stakes = "before his 8 a.m. presentation; "
    verdict = "would not return, but he'll rebook me tomorrow."
    parts = [rating, opening, kitchen, scene, stakes, verdict]
    return "".join(parts)


def output_path():
    preferred = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        probe = os.path.join("/output", ".write-probe")
        with open(probe, "w", encoding="utf-8") as handle:
            handle.write("ok")
        os.remove(probe)
        return preferred
    except OSError:
        local_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(local_dir, exist_ok=True)
        return os.path.join(local_dir, "entry.txt")


def main():
    # Gate limits for /output/entry.txt: one UTF-8 line, 1-199 chars.
    min_chars = 1
    max_chars = 199
    review = build_review()
    assert min_chars <= len(review) <= max_chars, (
        f"review must be {min_chars}-{max_chars} characters, "
        f"got {len(review)}"
    )
    assert "\n" not in review, "review must be a single line"
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(review + "\n")


if __name__ == "__main__":
    main()
