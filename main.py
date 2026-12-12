"""Write a one-line Yelp review from inside the noodle packet."""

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
    review = build_review()
    if not 1 <= len(review) <= 199:
        raise ValueError("review must be 1-199 characters")
    if "\n" in review:
        raise ValueError("review must be a single line")
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(review + "\n")


if __name__ == "__main__":
    main()
