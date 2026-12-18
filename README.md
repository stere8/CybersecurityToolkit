# Cybersecurity Toolkit

Small Python utilities for practicing digital forensics. Each tool lives in its own folder and can be run independently.

## SHA-256 file hasher

[`hashing/hasher.py`](hashing/hasher.py) reads a file in binary mode and prints its SHA-256 digest as 64 lowercase hexadecimal characters. It uses Python's built-in `hashlib` module and requires no third-party packages.

### Try it on Windows

From the repository root, run the script with Python 3.

```powershell
py .\hashing\hasher.py
```

At the prompt, enter the following path without quotes to hash the script itself.

```text
hashing\hasher.py
```

You can also enter an absolute path to another file. Relative paths start from the directory where you launched Python.

### Verify the result

Run this command in PowerShell from the same directory.

```powershell
(Get-FileHash -LiteralPath .\hashing\hasher.py -Algorithm SHA256).Hash.ToLowerInvariant()
```

Compare all 64 characters. Both tools should produce the same digest for the same file bytes. The PowerShell command converts the output to lowercase to make comparison easier.

### What the result tells you

A match against a trusted reference digest for the same evidence item strongly supports that the file contents match. A digest alone cannot identify the author or establish that a file is safe to run.

### Limitations

- The script reads the entire file into memory. Use small practice files.
- Missing or inaccessible files raise Python errors.
- The script prints a digest. You must compare it with the reference yourself.
- Importing the script also starts the interactive prompt.

## Practice data

Use synthetic files for exercises. Keep real evidence, credentials, and private investigation records outside the repository. Review staged files before each commit.
