# Architecture audit

- Project, exact Git SHA or snapshot, dirty diff and scope
- Deslop Engineering version and release revision, tier and rationale
- Environment, constraints, entry points and exclusions
- Static tools with version, command, exit, rules, language/config, scope and raw artifact. Record actual analysis coverage and gaps.
- Test discovery, commands actually run, pass/fail/skip counts, missing setup and pre-existing failures
- Current architecture and dependency direction, responsibilities, relevant state owners and lifecycle transitions
- Gate evidence and priority of follow-up, including bounded safe refactoring options

| Finding and lens | Revision/path/symbol or lines | Contract and consequence | Severity and evidence status | Static proof or observed result | Reproduction and disposition |
| --- | --- | --- | --- | --- | --- |

Distinguish verified experiments, static evidence and claims blocked by current conditions. Identify unrun checks and attach local evidence when warranted.
