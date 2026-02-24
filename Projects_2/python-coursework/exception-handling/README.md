# Exception Handling — Python Error Handling and I/O

Python exercises covering exception handling, binary I/O, pickle serialization, regular expressions, and web crawling.

## Files

| File | Description |
|---|---|
| `InvalidRadiusException.py` | Custom exception class for invalid radius values |
| `ProcessExceptionObject.py` | Demonstrates catching and using exception objects |
| `testException.py` | Exception handling test driver |
| `DetectEOF.py` | Detecting end-of-file during input |
| `BinaryIODemo.py` | Binary file reading and writing |
| `AddressBook.py` | Pickle-based address book (serialize/deserialize contacts) |
| `CountEachLetter.py` | Counts character frequency in a string |
| `CountEachLetterURL.py` | Counts character frequency from a URL's content |
| `WebCrawler.py` | Simple web crawler using `urllib` |
| `address.dat` | Pickle data file for address book |
| `numbers.dat` | Binary data file |
| `pickle.dat` | Pickle data file |
| `paragraph.txt` | Text sample for letter counting |

## Running

```bash
python testException.py
python AddressBook.py
python WebCrawler.py
# etc.
```

## Requirements

- Python 3.x
- Internet connection (for `WebCrawler.py` and `CountEachLetterURL.py`)
