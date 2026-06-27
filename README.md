# PDF Password Remover

**A simple Python command-line tool to remove password protection from encrypted PDF files.**

PDF Password Remover lets you decrypt a password-protected PDF and save an
unlocked copy from your terminal. Give it the correct password and it removes the
encryption, producing a clean, unprotected PDF — fast, lightweight, and open
source. Built on [pypdf](https://pypi.org/project/pypdf/).

## Features

- 🔓 Remove password protection from any encrypted PDF you have the password for
- 🖥️ Simple command-line interface (CLI) with `--help`
- 🔐 Secure password prompt — no need to type your password into shell history
- 🛡️ Safe by default — won't overwrite existing files unless you pass `--force`
- 🪶 Lightweight — a single Python script with one dependency
- ✅ Cross-platform — works on Windows, macOS, and Linux

## Requirements

- Python 3.7 or newer
- [pypdf](https://pypi.org/project/pypdf/)

## Installation

Clone the repository and install the dependencies:

```bash
git clone https://github.com/<your-username>/pdf-password-remover.git
cd pdf-password-remover
pip install -r requirements.txt
```

## Usage

```bash
python password_remover.py <input_pdf> <output_pdf> [options]
```

### Options

| Option | Description |
| --- | --- |
| `-p`, `--password` | Password for the protected PDF. If omitted, you are prompted securely. |
| `-f`, `--force` | Overwrite the output file if it already exists. |
| `--version` | Show the program version and exit. |
| `-h`, `--help` | Show the help message and exit. |

### Examples

**Remove a PDF password** by passing it on the command line:

```bash
python password_remover.py protected.pdf unprotected.pdf -p mypassword
```

**Unlock a PDF with a secure prompt** (recommended — keeps the password out of
your shell history):

```bash
python password_remover.py protected.pdf unprotected.pdf
```

**Overwrite an existing output file:**

```bash
python password_remover.py protected.pdf unprotected.pdf -p mypassword --force
```

## How it works

The tool opens the encrypted PDF with [pypdf](https://pypi.org/project/pypdf/),
decrypts it using the password you provide, copies every page into a new
document, and writes out an unprotected PDF with no password required to open it.

## Exit codes

- `0` — password removed successfully
- `1` — an error occurred (file not found, wrong password, output file exists, etc.)

## Frequently asked questions

**Can this remove a PDF password without knowing the password?**
No. This tool is not a password cracker. You must already know the correct
password — it only removes the encryption once the document is unlocked.

**Is it safe to use?**
Yes. It runs entirely on your own machine, never uploads your files anywhere, and
makes a new copy rather than modifying your original PDF.

**What kinds of PDF passwords are supported?**
PDFs encrypted with a user (open) password that you know. Owner-password-only
restrictions and unknown passwords are out of scope.

## Disclaimer

This tool only works when you already know the password. It does **not** crack,
guess, or bypass PDF passwords, and is intended only for documents you own or are
authorized to access. Use it responsibly and in compliance with applicable laws.

## Contributing

Contributions, bug reports, and feature requests are welcome. Feel free to open
an issue or submit a pull request.

## License

Licensed under the [Apache License 2.0](LICENSE).
