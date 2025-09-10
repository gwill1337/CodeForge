# CodeForge

![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python&logoColor=white)
![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20Linux-lightgrey?logo=windows&logoColor=white)
![AES](https://img.shields.io/badge/Crypto-AES%2FGCM-green?logo=probot&logoColor=white)

## About
CodeForge this tool for translate text/num message to bin/hex, encrypt and decrypt, and also support encrypt/decrypt files with AES-GCM and more.

## Requirements 
Need to install [rich](https://pypi.org/project/rich/) with Pypi:
```python
pip install rich
```
or:
```python
python -m pip install rich
```
and [pycryptodome](https://pypi.org/project/pycryptodome/) with:
```python
pip install pycryptodome
```

## Usage
This tool work in cmd and has 8 functions:
```python
-MTB --MessageToBin #<--- Message to bin code

-BTM --BinToMessage #<--- Bin code to message

-MTH --MessageToHex #<--- Message To Hex Code

-HTM --HexToMessage #<--- Hex code To Num/Text

-EC --EnCrypt #<--- Encrypt message 

-DC --DeCrypt #<--- Decrypt message

-ECF --EnCryptFile #<--- Encrypt file

-DCF --DeCryptFile #<--- Decrypt file

#and all this function except EnCryptFile and DeCryptFile have flag -S or --Show that enable nice showing effect

-S --Show
```