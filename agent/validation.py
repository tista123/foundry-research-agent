def validate_quote(
    quote: str,
    passages: list[str]
) -> bool:

    quote = quote.strip()

    if not quote:
        return False

    return any(
        quote in passage
        for passage in passages
    )