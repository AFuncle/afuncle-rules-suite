# Engineering guidance for Claude Code

For every non-trivial software feature, bug, refactor, architecture change, frontend change, API/database change, or high-risk production change, use `/afuncle-rules`.

Keep repository-specific commands, architecture facts, and local conventions in this file. Do not duplicate the full skill here.

The skill's governing sequence is:

1. Classify risk and define success.
2. Verify project value and relevant code context.
3. Plan the smallest safe change.
4. Implement with project conventions.
5. Verify with fresh evidence.
6. Review the diff and report remaining risk.
