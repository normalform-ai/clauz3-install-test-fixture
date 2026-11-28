"""Email predicates for the install-test fixture trusted layer.

A minimal, deliberately small contract vocabulary. Mirrors a slice of the
in-tree ``examples/email/`` trusted layer so the install + prove cycle has
something to chew on, without re-shipping the whole example.
"""

from clauz3.spec import ContractSpec, contract, effect
from clauz3.spec import no_guarantees as core_no_guarantees

Email = effect("send_email")


@contract
def no_guarantees() -> ContractSpec:
    """Make no guarantees about email effects."""
    return core_no_guarantees()


@contract
def only(addresses: list[str]) -> ContractSpec:
    """Guarantee every sent email targets one of these addresses."""
    return Email.all(lambda e: e.addr in addresses)


@contract
def unique_recipients() -> ContractSpec:
    """Guarantee no recipient is emailed twice on any reachable path."""
    return Email.distinct(lambda e: e.addr)


@contract
def at_most(count: int) -> ContractSpec:
    """Guarantee at most ``count`` emails are sent."""
    return Email.count() <= count
