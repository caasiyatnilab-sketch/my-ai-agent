## 2024-06-27 - Calculator DoS via Large Numeric Results
**Vulnerability:** The `Calculator` tool was vulnerable to Denial of Service (DoS) via resource exhaustion. Large exponents (e.g., `2**2**27`) or multiplications of huge integers could hang the process or consume excessive CPU and memory.
**Learning:** Python's `abs()` on extremely large integers can raise `OverflowError` when the result is compared to a float, because Python attempts to convert the large integer to a float for the comparison.
**Prevention:** Use explicit `try...except OverflowError` blocks around both the arithmetic operations and the magnitude checks when dealing with potentially unbounded user-supplied math expressions.
