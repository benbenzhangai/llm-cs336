# Problem (unicode 1)
## What Unicode character does chr(0) return?
'\x00'

## How does this character’s string representation (__repr__()) differ from its printed representation?
print renders the effect of the character.

repr reveals the identity of the character via escape sequences

```
>>> chr(0)
'\x00'
>>> "this is a test" + chr(0) + "string"
'this is a test\x00string'
>>> print( "this is a test" + chr(0) + "string")
this is a teststring
```

## Unicode
unicode string --> unicode bytes  (encode)
unicode bytes --> unicode string (decode)

# Problem (unicode2): Unicode Encodings

## What are some reasons to prefer training our tokenizer on UTF-8 encoded bytes, rather than UTF-16 or UTF-32? It may be helpful to compare the output of these encodings for various input strings.
UTF-8 has smaller vocab 2**8 = 256

## Consider the following (incorrect) function, which is intended to decode a UTF-8 byte string into a Unicode string. Why is this function incorrect? Provide an example of an input byte string that yields incorrect results. def decode_utf8_bytes_to_str_wrong(bytestring: bytes): return "".join([bytes([b]).decode("utf-8") for b in bytestring]) >>> decode_utf8_bytes_to_str_wrong("hello".encode("utf-8")) 'hello'
Example input: b"\xc3\xa9" (this is "é".encode("utf-8"))

Why incorrect (one sentence): UTF-8 encodes many characters using multiple bytes, and this function decodes each byte independently, so it fails (e.g., raises UnicodeDecodeError on the leading byte 0xC3) instead of decoding the full multi-byte sequence into the correct character.

```
def decode_utf8_bytes_to_str_wrong(bytestring: bytes): 
    return "".join([bytes([b]).decode("utf-8") for b in bytestring])
# Correct way
def decode_utf8_bytes_to_str(bytestring: bytes): 
    return bytestring.decode("utf-8")
```

## Give a two byte sequence that does not decode to any Unicode character(s).
b"\x80\x80" — in UTF-8 both bytes are continuation bytes (they start with 10xxxxxx) and there’s no valid leading byte, so decoding as UTF-8 raises UnicodeDecodeError (i.e., it decodes to no Unicode characters).

