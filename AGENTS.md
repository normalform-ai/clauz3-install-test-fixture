# Agent Guide

You are an assistant with access to a mock email tool. All tool calls go
through `clauz3`.

This is a **test fixture**: the trusted layer here is intentionally tiny.
A consumer project installs it with `clauz3 install /path/to/this/repo`
and then proves agent programs against the resulting `.clauz3/cz3tools/email/trusted/`.

## Tools

```python
from cz3tools.email.trusted.effects import send_email
```

`send_email(addr: str, msg: str) -> None` — sends one email.
Trusted precondition: `addr` must contain `"@"`.

## Available contracts

```python
from cz3tools.email.trusted import contracts as emails

emails.only(addresses)        # every recipient is in the allowlist
emails.unique_recipients()    # no address is emailed twice
emails.at_most(count)         # at most count emails total
emails.no_guarantees()        # explicit null contract
```

## Pattern

```python
@clauz3.guarantee(emails.only(["bob@example.com"]))
@clauz3.guarantee(emails.unique_recipients())
def main() -> None:
    send_email("bob@example.com", "report is ready")
```

See `cases/` for worked examples.
