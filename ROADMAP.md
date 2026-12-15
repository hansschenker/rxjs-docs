# Advanced RxJS Operator Documentation — AD-01 to AD-20

**One operator per session. One mental model. One A4 page.**

The completed [withLatestFrom reference](operators/withLatestFrom.md) is the model for this series. Use the [operator template](templates/operator.md) for every new page, targeting RxJS 7.8.2.

Planned start: **2026-12-16 (AD-01)**. The aim is to work through one operator per day, collaboratively; the pace can adapt as needed.

## Roadmap

| ID | Operator | Semantic behavior | Status |
|---|---|---|---|
| AD-01 | `combineLatestWith` | Combine latest values on any input emission after readiness | Next |
| AD-02 | `zipWith` | Combine values by corresponding sequence positions | Planned |
| AD-03 | `forkJoin` | Combine final values after all sources complete, if each emitted | Planned |
| AD-04 | `raceWith` | Select the first emitting source; early termination can end the race | Planned |
| AD-05 | `mergeMap` | Allow overlapping inner executions | Planned |
| AD-06 | `switchMap` | Retain only the latest inner execution | Planned |
| AD-07 | `concatMap` | Queue inner executions | Planned |
| AD-08 | `exhaustMap` | Ignore new inputs while busy | Planned |
| AD-09 | `mergeScan` | Accumulate state through potentially concurrent inner executions | Planned |
| AD-10 | `expand` | Recursively generate reactive values | Planned |
| AD-11 | `debounce` | Retain the latest value after a dynamically controlled quiet period | Planned |
| AD-12 | `throttle` | Gate values using a dynamic duration | Planned |
| AD-13 | `audit` | Emit the latest value when a dynamic duration emits | Planned |
| AD-14 | `sample` | Select the latest new value on an external trigger | Planned |
| AD-15 | `bufferToggle` | Collect values into dynamically opened and closed batches | Planned |
| AD-16 | `windowToggle` | Distribute values into dynamically opened and closed chunks | Planned |
| AD-17 | `groupBy` | Partition values into keyed Observables | Planned |
| AD-18 | `retry` | Reconnect after an error, subject to its retry policy | Planned |
| AD-19 | `share` | Share an execution through a configurable connection policy | Planned |
| AD-20 | `shareReplay` | Share an execution and replay retained values | Planned |

## Six semantic groups

| Range | Semantic group |
|---|---|
| AD-01–AD-04 | Source Coordination |
| AD-05–AD-08 | Higher-Order Computation |
| AD-09–AD-10 | Reactive State & Recursion |
| AD-11–AD-14 | Temporal Gating |
| AD-15–AD-17 | Batching, Chunking & Grouping |
| AD-18–AD-20 | Recovery & Distribution |

## Definition of done

- Exactly ten succinct behavior statements, including the compact Operator Type Notation.
- One focused marble diagram and one minimal, explicitly typed TypeScript example with meaningful output.
- Essential boundary conditions and a comparison with a closely related operator.
- Verify against the pinned RxJS 7.8.2 implementation and relevant tests; distinguish executed tests from expected properties.
- Verify one A4 page with the [print validator](scripts/print_operator.py).
- Commit the page and update this roadmap with its link and status.

## Next session

**AD-01 — `combineLatestWith`**

Compare its Trigger Policy with `withLatestFrom`: once all inputs are ready, either input can trigger a combined output, rather than only the primary source. The tuple type alone cannot reveal this difference.
