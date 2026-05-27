import deal


@deal.pre(lambda addr, msg: "@" in addr, message='addr must contain "@"')
@deal.has("trusted")
def send_email(addr: str, msg: str) -> None:
    """MOCK trusted email sender.

    Does not actually send anything; the body is opaque to the prover, which
    sees only the trusted call as an effect fact.
    """
    pass
