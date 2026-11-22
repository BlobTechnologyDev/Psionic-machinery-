# Copilot repository instructions

- Keep changes small and reviewable.
- Preserve existing public APIs unless a breaking change is explicitly requested.
- Add tests for any interpreter or decoder behavior changes.
- Never execute untrusted repository content.
- Do not add real-device, biological-control, exploit, or destructive capabilities without independent review.
- For GitHub rulesets, create a preview first and require explicit approval before applying it.
- Never copy private or licensed content without authorization.
- Clearly distinguish scientific measurements from symbolic or fictional interpretations.

## Ruleset workflow

When asked to manage rulesets:

1. Confirm owner, repository or organization, scope, branch/tag target, and ruleset name.
2. Produce the intended API JSON or a human-readable table.
3. Display the bypass actors and push restrictions.
4. Request explicit approval.
5. Apply only after approval.
6. Return the ruleset ID and final settings.

Repository ruleset API:
- `POST /repos/{owner}/{repo}/rulesets`
- `GET /repos/{owner}/{repo}/rulesets`
- `PUT /repos/{owner}/{repo}/rulesets/{ruleset_id}`
- `DELETE /repos/{owner}/{repo}/rulesets/{ruleset_id}`

Organization ruleset API:
- `POST /orgs/{org}/rulesets`
- `GET /orgs/{org}/rulesets`
- `PUT /orgs/{org}/rulesets/{ruleset_id}`
- `DELETE /orgs/{org}/rulesets/{ruleset_id}`
