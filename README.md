# FileLocker Lite

A lightweight command-line tool for encrypting and decrypting files using XOR encryption.

## Features

- User authentication with password hashing
- File encryption and decryption
- Session activity logging
- Simple interactive menu

## Requirements

- Python 3.x

## Usage
```bash
python filelocker.py
```

On first run, you will be prompted to create an account. After that, login is required on each session.

## Menu Options

| Option | Description |
|--------|-------------|
| Lock Files | Encrypts all files in the `vault/` folder |
| Unlock Files | Decrypts all `.boomPKG` files in the `vault/` folder |
| Logs | View session activity |
| Exit | Exit the program |

## Notes

- Place files you want to encrypt inside the `vault/` folder
- Encrypted files will have the `.boomPKG` extension
- Do not lose your credentials — there is no recovery option