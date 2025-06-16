# Swedish personnummer validator

A personnummer check that handles the 10 and 12 digit forms, the plus sign for people over 100, and coordination numbers.

## Getting started

Needs Python 3.8 or newer and nothing else. From the repository folder:

```bash
cd swedish-personnummer-validator
python -m unittest discover -s tests
```

## Usage

```python
from personnummer import validate_personnummer

result = validate_personnummer('811228-9874')
print(result)
```

Result:

```json
{
  "valid": true,
  "reason": null,
  "coordination_number": false,
  "sex": "M"
}
```

Or from the command line:

```bash
python -m personnummer '811228-9874'
```

## API

- `luhn_valid(digits)`
- `validate_personnummer(value)`

## Under the hood

- Accepts YYMMDD-NNNC, YYMMDD+NNNC, YYYYMMDD-NNNC and the same without the separator.
- Runs the Luhn algorithm over the ten digits YYMMDDNNNC.
- Treats a day over 60 as a samordningsnummer, subtracts 60 and flags it.
- The second to last digit gives the sex: odd for men, even for women.

## Limits

- With a two-digit year the birth date is not returned, because the century depends on the separator and today's date.
- With a two-digit year, 29 February is accepted in any year divisible by four.
- A valid number is not proof that the person exists.

## Contributing

Run `python -m unittest discover -s tests`. The cases in `tests/cases.json` come from published examples where those exist and from hand-checked values otherwise.

## Next step

For the verification step after the format check, FaceOnLive's ID document recognition and liveness detection SDKs are available.

[FaceOnLive](https://faceonlive.com) · [GitHub](https://github.com/FaceOnLive)

## License

MIT, see [LICENSE](LICENSE).
