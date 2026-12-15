# `withLatestFrom` — enrich on primary emission

## Behavior at a glance

- **1. Intention:** Enrich a source event with the latest context values.
- **2. Family / topology:** Combination; primary + auxiliaries; first-order.
- **3. Type:** `withLatestFrom(B*, …): A* → [A, B, …]*`
- **4. Parameters:** Auxiliary inputs in order; optional final projector.
- **5. Trigger / time:** Only primary next triggers output; no new clock.
- **6. Selection / cardinality:** Drop early primary values; then one output per primary next.
- **7. State:** Keep each auxiliary’s latest value; ready when all have emitted.
- **8. Output:** Tuple in argument order; optional projector `(A, B, …) → R`.
- **9. Termination:** Primary completion completes; input or projector error terminates.
- **10. Lifetime / sharing:** Auxiliaries connect first; teardown closes all; no sharing added.

## Intuition — one reactive trace

```text
clicks$    -a----b----c--|
seconds$   ---0----1------
keys$      ----x----y-----
result$    ------p----q--|
p = [b, 0, x]     q = [c, 1, y]
```

The early click `a` is dropped. Context changes alone do not produce output.

## Specification — one minimal typed example

`MouseEvent* → [MouseEvent, number, string]*`

```ts
import { fromEvent, timer, map, withLatestFrom } from 'rxjs';
import type { Observable, Subscription } from 'rxjs';

const clicks$: Observable<MouseEvent> =
  fromEvent<MouseEvent>(document, 'click');
const seconds$: Observable<number> = timer(0, 1000);
const keys$: Observable<string> =
  fromEvent<KeyboardEvent>(document, 'keydown').pipe(map(e => e.key));

const clickWithContext$: Observable<[MouseEvent, number, string]> =
  clicks$.pipe(withLatestFrom(seconds$, keys$));

const connection: Subscription = clickWithContext$.subscribe(
  ([click, seconds, key]) =>
    console.log(`${click.type} with timer ${seconds} and last key ${key}`)
);
// On view teardown: connection.unsubscribe();
```

**Possible output:** `click with timer 2 and last key Shift`

## Verification — behavior boundaries

- **Given** all auxiliaries are ready, **when** a click arrives, **then** emit exactly one tuple.
- An auxiliary that completes retains its last value; if it never emitted, readiness is impossible. Zero auxiliaries also suppress all values in 7.8.2.
- **Distinguish from:** `combineLatestWith` also emits on auxiliary changes after readiness.

RxJS 7.8.2 · [API](https://rxjs.dev/api/operators/withLatestFrom) · [Pinned implementation](https://github.com/ReactiveX/rxjs/blob/7.8.2/src/internal/operators/withLatestFrom.ts)
