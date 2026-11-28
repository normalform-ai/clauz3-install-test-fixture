# clauz3-install-test-fixture

A tiny external trusted layer used as a fixture for testing the
[clauz3](https://github.com/normalform-ai/clauz3) `install` command's
cross-repo path.

This repo is **not** a production tool. It exists so we can verify that
`clauz3 install` correctly copies a trusted `cz3tools/<domain>/` layer out of
an arbitrary external repo into a consumer project, and that the consumer's
prover then accepts agent programs written against the installed layer.

## Layout

```
cz3tools/email/trusted/
    effects.py    # send_email(addr, msg)
    contracts.py  # only, unique_recipients, at_most, no_guarantees
cases/
    only_bob_pass.py
    only_bob_fail.py
```

## Usage (end-to-end test)

```bash
git clone https://github.com/normalform-ai/clauz3-install-test-fixture.git
cd /path/to/some/consumer-project
clauz3 install /path/to/clauz3-install-test-fixture --skills
# -> .clauz3/cz3tools/email/ and .clauz3/skills/email/SKILL.md are created
clauz3 prove --trusted-root .clauz3/cz3tools/email/trusted plan.py
```

Where `plan.py` is an agent-authored program that imports
`cz3tools.email.trusted.effects.send_email` and decorates `main` with
`@clauz3.guarantee(...)`. See `cases/only_bob_pass.py` and
`cases/only_bob_fail.py` for examples.

## Why this exists separately

`clauz3 install` today supports two source schemes: local filesystem paths
and the bundled `stdlib:` scheme. There is no git/URL scheme; the
"cross-repo" install flow is therefore `git clone <repo> && clauz3 install
./<clone>`. This fixture is the smallest convincing external repo to
exercise that flow without depending on any in-tree clauz3 example.

The trusted-layer contents are deliberately a slim subset of the in-tree
`examples/email/` layer.
