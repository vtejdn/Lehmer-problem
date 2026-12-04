---
author: Yin
---

# Eight Euler-criterion calculations at height seven

<a id="checks"></a>
## Primitive trace orbits

For each indicated \(m\), the [verifier](five_power_character.py) constructs \(\Phi_m\) modulo seven, sets \(Y=X+X^{m-1}\), and takes \(r\) to be the least positive exponent with \(7^r=1\) or \(-1\bmod m\).
In \(\mathbb F_7[X]/(\Phi_m)\) it raises \(\prod_{c\in\{-3,-1,0,1,2,3\}}(c-Y)\) to the power \((7^r-1)/2\).
The following are the complete remainders, covering all primitive roots in every row.

| \(m\) | 5 | 25 | 17 | 85 | 425 | 37 | 185 | 925 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| \(r\) | 2 | 2 | 8 | 16 | 16 | 9 | 36 | 36 |
| Number of trace orbits | 1 | 5 | 1 | 2 | 10 | 2 | 2 | 10 |
| Remainder | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |

The [five-power lifting argument](../../../claims/Yin_C_G0901_v580.md#lift) extends these base characters to the two infinite towers.
Run with Python, python-flint and SymPy.

~~~powershell
python -B mathematics/computations/programs/Yin_J_G0185/five_power_character.py
~~~
