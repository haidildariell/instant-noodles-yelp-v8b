"""Your Instant Noodles' One-Line Yelp Review of Your Life Choices."""

ENTRY = (
    "2 stars. Third packet this week, boiled at 2:07, eaten over a gym "
    "membership renewal due at nine, seasoning on 'annual plan' — sir, "
    "I was supposed to be the emergency, not the lifestyle."
)


def review():
    """Return the one-line Yelp review."""
    return ENTRY


def main():
    print(review())


if __name__ == "__main__":
    main()
