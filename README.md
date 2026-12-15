# RxJS Operator Documentation

**One operator. One mental model. One A4 page.**

A behavior-first reference for RxJS 7.8.2, built around the Reactive Mental Model rather than the complexity of the API declarations.

## Start here

- [Operator documentation template](templates/operator.md)
- [Reference page: withLatestFrom](operators/withLatestFrom.md)
- [Advanced operator documentation roadmap (AD-01–AD-20)](ROADMAP.md)

## The documentation standard

Every operator page begins with exactly ten concise behavior statements in the same order: intention; family/topology; type; parameters; trigger/time; selection/cardinality; state; output; termination; lifetime/sharing. These give the reader the semantic overview before seeing code.

The remainder follows **Intuition → Specification → Verification**: one small time-value or marble trace, one explicitly typed practical example with meaningful output, and the decisive boundary checks. A close alternative is distinguished by its behavior, not merely its name.

Use semantic stream names, explicit Observable types, and meaningful console messages. All three reinforce the same Reactive Mental Model. Keep business logic in user functions; expose the stream coordination policy in the operator.

### Succinct type notation

Use the Cω-inspired [RxJS TypeScript shorthand notation](https://github.com/hansschenker/rxjs-ts-shorthand-notation):

- `A*` = `Observable<A>`; an asterisk describes a stream, not a guarantee of emissions.
- `A* → B*` = a pipeable operator's stream transformation (the existing notation also writes `=>`).
- `[A, B]*` = a stream of tuples; `[A*, B*]` = a tuple of streams.
- `(B*)*` = a higher-order stream. Show the actual input/output shape.
- `…` = additional typed arguments or tuple positions; show important overloads in words or shorthand.

For a creation function, write its parameterized output shape instead of inventing a source stream. The type describes shape; the ten lines describe behavior. `ObservableInput` alternatives may be noted where relevant; the shorthand focuses on Observable inputs.

### A4 is a hard budget

Use one A4 portrait page (210 × 297 mm), 15 mm margins, 10 pt body, and 9 pt code or larger. Ten overview rows are mandatory; aim for one physical line per row. Target one 3–6 line trace, one example of at most 18 lines, and three short verification bullets. Move extended overloads, formal models, implementation details and exhaustive tests to linked material instead of shrinking text or expanding the page. If a boundary is essential, keep it in the page.

Markdown is the authoritative source. The small [print validator](scripts/print_operator.py) renders the supported Markdown format to PDF and refuses an overview other than ten entries, over-wide code/trace lines, or a page count other than one. It uses Pandoc, Python 3, ReportLab and DejaVu fonts (set `RXJS_DOCS_FONT_DIR` if needed).

```sh
python -m pip install reportlab
python scripts/print_operator.py templates/operator.md operator-template.pdf
python scripts/print_operator.py operators/withLatestFrom.md withLatestFrom.pdf
```

Before accepting an operator page, verify the rendered PDF is exactly one A4 page, all ten overview rows are present, the code and trace agree, and the declared semantics agree with the pinned RxJS 7.8.2 source and tests. Verification bullets state expected properties; they are not a claim of executed tests.

Related formal specifications and full operator catalogs can stay in their existing repositories. This project is the concise human-facing documentation layer.


## Attribution

Hans Schenker directs the RxJS Deep Dive project and its teaching philosophy. **ChatGPT (GPT-6.2, OpenAI)** contributed the behavior-first documentation template, reference page, and A4 print validator, with the existing Cω-inspired notation and RxJS 7.8.2 as foundations. See [CONTRIBUTORS.md](CONTRIBUTORS.md).
