# `[operatorName]` — [semantic action]

## Behavior at a glance

- **1. Intention:** [What reactive problem does it solve?]
- **2. Family / topology:** [Semantic family; source relationships; FO/HO]
- **3. Type:** `operator(parameters): A* → B*` [include key alternatives]
- **4. Parameters:** [Strategy, parameterization, defaults]
- **5. Trigger / time:** [Which notification triggers work? Clock/scheduler?]
- **6. Selection / cardinality:** [What is emitted, suppressed or delayed?]
- **7. State:** [What is remembered per execution?]
- **8. Output:** [Value shape, ordering and projection]
- **9. Termination:** [Completion and errors, including boundary cases]
- **10. Lifetime / sharing:** [Activation, cancellation, concurrency, sharing]

## Intuition — one reactive trace

```text
source$  [input marble sequence]
control$ [optional additional input / control sequence]
result$  [expected marble sequence]
```

[Explain the decisive event and why the output follows.]

## Specification — one minimal typed example

```ts
// Explicit Observable types on inputs and output.
// Meaningful names express the domain and stream roles.
// Apply only the operators necessary for the example.
// Connect the output to a meaningfully named side effect.
// Identify cancellation when the execution is no longer needed.
```

**Expected output:** [Concrete values or meaningful console messages.]

## Verification — behavior boundaries

- **Given** [state], **when** [trigger], **then** [expected behavior].
- [Check the important edge condition, termination and cancellation.]
- **Distinguish from:** [Closest operator and its different policy.]

RxJS 7.8.2 · [Pinned API / source link] · [Optional executable test link]
