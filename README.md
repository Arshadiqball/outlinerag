# outlinerag

**Walk a document outline until the hop budget is spent, then stop and show the receipt.**

Walks a document outline and spends one hop per section. The trace stops with budget exhausted even if later sections exist.

Python 3.11 or newer. The standard library is the whole dependency list. No API keys.

## Test

```bash
python test_outlinerag.py
```

## API

`walk`

## License

MIT
