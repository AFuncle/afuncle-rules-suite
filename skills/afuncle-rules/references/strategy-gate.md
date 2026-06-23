# Strategy gate

This gate decides "whether to do it, and how to do it now in a way that best fits the project." It is not a long business-consulting essay.

## 1. Project main line

Describe in one sentence the most important result for the project right now. Then judge this task as:

- directly strengthens the main line;
- supports the main line;
- marginal benefit;
- distracts from the main line.

If you cannot determine this from the repo, docs, or user request, do not invent product strategy; state only technical-layer assumptions.

## 2. Real problem and evidence

Distinguish:

- observed facts;
- explicit user requests;
- reasonable inferences;
- unverified assumptions.

Ask: are we solving a root cause, a process bottleneck, or a surface symptom?

## 3. Value and cost

Assess:

- user/business value;
- engineering value;
- development and testing cost;
- long-term maintenance cost;
- cognitive and operational complexity;
- performance, dependency, and security cost;
- opportunity cost.

Do not list only benefits. Give at least one most-credible negative second-order effect.

## 4. Counterfactual and alternatives

Check:

- what happens if we do nothing?
- can config, reuse, process, or a smaller change solve it?
- can a disposable experiment validate the core assumption first?
- is this feature just compensating for an underlying design problem?

Compare multiple options only when the routes differ materially.

## 5. Reversibility and complexity budget

Prefer changes that are:

- easy to undo;
- data-compatible;
- locally scoped;
- independently verifiable;
- not demanding future commitments.

A new abstraction must answer: does it represent the same business concept, will it change together, and does it reduce real complexity?

## 6. Decision

You must output one of:

- **DO NOW**: clear value, reasonable scope;
- **NARROW**: right direction, but current scope is too large;
- **VALIDATE FIRST**: a key assumption lacks evidence;
- **DEFER**: valuable but not the current bottleneck;
- **DO NOT DO**: off the main line, or cost clearly exceeds value.

Then give the smallest viable path and the boundary of "explicitly not doing now."

## 7. Next highest-value goal

After the task, recommend only one follow-up that best removes a bottleneck, adds evidence, or reduces risk.

If the current change is already enough and there is no obvious high-value follow-up, write "no expansion needed." Do not manufacture work to look proactive.

## Backlog comparison (only when ranking is needed)

A coarse 1–5 score can help trade-offs:

```text
Priority ≈ (Value × Confidence × Urgency) / (Effort × Risk)
```

Scores must be backed by evidence; do not treat false precision as a conclusion.
