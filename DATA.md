# Data availability

This starter ships with synthetic examples embedded in the source. No external input is required for the offline demo.

The demo uses synthetic manuscript text. Keep manuscripts, reviews, reference libraries, and submission records in local ignored folders.

For future inputs, record source, version or retrieval date, usage terms, transformations, and validation status in a local data register.

## Synthetic workflow fixture

`examples/manuscript.md` uses UTF-8 Markdown. It was written by hand to exercise the workflow and carries no field or experimental measurements.

Use UTF-8 Markdown. The scanner reports one-based lines containing [TODO], [TBD], or [CITATION NEEDED], matched case-insensitively. Quoted markers also count.
