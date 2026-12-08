# Academic Research Tools

**Experimental toolkit with an offline manuscript check**

The methodology below is a proposed design. The runnable example uses synthetic inputs.

## Research question

Which repeatable local checks can catch unresolved drafting tasks before a manuscript is circulated?

## Proposed workflow

Begin with a Markdown placeholder scanner that reports line numbers and leaves input files untouched. Use explicit marker syntax and local execution, and document which formats the check supports. Add bibliography and submission checks as separate tools once the input contract is clear.

## Validation and uncertainty

Check known positive and negative examples, including mixed case and multiple matches. Review false positives such as placeholders intentionally quoted in a methods appendix.

## Prototype scope

The runnable demo scans synthetic Markdown, or a file provided as a command-line argument.

## Next milestone

Add an optional report format for automation and a way to exclude designated quoted or example sections.

## Run the workflow

Report unresolved Markdown drafting markers as a machine-readable list of line numbers. The optional strict mode exits with status 1 when unresolved markers are present.

The default input is the bundled synthetic sample. Pass a path to run against another file with the same format.

```sh
python workflow.py
python workflow.py examples/manuscript.md
python -m unittest -v
```

The JSON report is written to standard output. Save it locally with `python workflow.py > report.json`. Keep any output derived from unpublished inputs in an ignored directory.

## Run the demo

The offline example uses Python 3.8 or later and the standard library.

```sh
python -m pip install -r requirements.txt
python demo.py
```

The console output illustrates behavior with synthetic values.

## Repository layout

| Path | Purpose |
| --- | --- |
| `workflow.py` | Command-line input and reporting workflow |
| `examples/` | Synthetic input with documented schema |
| `test_workflow.py` | Tests for the sample and a boundary case |
| `demo.py` | Runnable synthetic example |
| `requirements.txt` | Python dependency declaration |
| `DATA.md` | Input and provenance notes |
| `data/`, `outputs/`, `private/` | Optional local directories ignored by Git |

## Data availability

The runnable examples supply their own synthetic values. See [DATA.md](DATA.md) for the planned inputs and provenance requirements.
