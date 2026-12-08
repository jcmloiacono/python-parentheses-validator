# Python Parentheses Validator

[English](#english) | [Italiano](#italiano)

## English

A small Python exercise for checking whether parentheses in a string are balanced and correctly ordered. This version updates an earlier exercise from [Python3 Personal](https://github.com/jcmloiacono/Python3-Personal/tree/master/Practicas).

### Usage

Python 3 is required; no third-party packages are needed.

```bash
python3 validator.py '(hello (world))'
# Valid
python3 validator.py '())('
# Invalid
```

The command returns exit code 0 for valid input and 1 for invalid input. It considers every `(` and `)` literally, including those inside quotes, and ignores all other characters. Empty input and text without parentheses are valid. It does not parse programming language syntax or validate other bracket types.

## Italiano

Un piccolo esercizio Python per verificare che le parentesi tonde in una stringa siano bilanciate e nell'ordine corretto. Questa versione aggiorna un precedente esercizio di [Python3 Personal](https://github.com/jcmloiacono/Python3-Personal/tree/master/Practicas).

### Utilizzo

È necessario Python 3; non servono pacchetti di terze parti.

```bash
python3 validator.py '(hello (world))'
# Valid
python3 validator.py '())('
# Invalid
```

Il comando restituisce il codice di uscita 0 per input validi e 1 per input non validi. Considera ogni `(` e `)` letteralmente, anche all'interno di virgolette, e ignora tutti gli altri caratteri. Input vuoti e testo senza parentesi sono validi. Non analizza la sintassi dei linguaggi di programmazione né verifica altri tipi di parentesi.
