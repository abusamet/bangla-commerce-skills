# Security Policy

## Reporting

Please report security issues privately through GitHub Security Advisories
for this repository instead of opening a public issue. Include steps to
reproduce and the affected version.

## Scope notes

- The CLI is offline and standard-library only; it reads SKILL.md files and
  copies skill folders on `install`.
- `serve` binds to 127.0.0.1 by default. Do not expose it to a network you
  do not trust; it has no authentication because it only displays the local
  skill pack.
- Skills are instructions for AI agents. Review any skill before installing
  it into an agent, exactly as you would review code.
