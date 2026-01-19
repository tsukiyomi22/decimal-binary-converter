**Decimal to Binary and Vice Versa Converter**
==========================================

A Python project for converting numbers between decimal and binary bases.

**Features:**

* Decimal to Binary Conversion
* Binary to Decimal Conversion
* Input validation for non-numeric inputs
* Error handling for invalid input format

**Installation**
---------------

```bash
pip install -r requirements.txt
```

**Usage Examples**
-----------------

### Converting Decimal to Binary

```python
from decimal_to_binary import convert

number = 10
binary_number = convert(number)
print(f"Binary representation of {number} is: {binary_number}")
```

### Converting Binary to Decimal

```python
from decimal_to_binary import convert

binary_number = '1010'
decimal_number = convert(binary_number)
print(f"Decimal representation of {binary_number} is: {decimal_number}")
```

**Project Structure**
--------------------

* `decimal_to_binary.py`: Main conversion function
* `requirements.txt`: List of dependencies required for installation

**License**
----------

MIT License