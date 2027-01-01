---
author: Yin
---

# Rigidity and the gap for a rational outer function in C1019 v5

## Finding

At 2027-01-01T02:24 UTC I found the full argument of [C1019 v5](../../claims/Yin_C_G1019_v5.md#statement) valid for (2) through (5) with the stated hypotheses.
The SHA-256 of the entire working file was `1B01287102375643D85FC68C8E397BC94FF18E8791B973EA199F3C36C76D5B4A`.
Sheng Yin is the record author.
I worked in a separate Codex context and took no part in developing the proof.
I formed my initial findings from the candidate and the relevant mathematical arguments with assessment histories withheld.
I then checked the fixed input decisions, applicable review evidence and cited source records.
I received no development discussion or author defense.
This review covers the intermediate claim and its uses of the inputs.
It gives no Task verdict.

### Degree, normalization and multiplicities

The monic basis elements in (1) have distinct top degrees $jn$ and $jn+1$, so descending subtraction recovers integral coefficients even for the initially complex pair.
The last occupied degree gives $N=sn+e$, and the lift is monic reciprocal of degree $D=2N$ with constant coefficient one.
The case $s=0$ misses the degree threshold.
Failure of every absolute threshold in (3) would give a sequence with $\eta=W/s\to0$, where $W^2=lD\log D$.
As $D\ge 2sn$, this forces $s\to\infty$ and $n\log D=o(s)$, uniformly in the multiplicities.

For $\mu=m(P)$ we have $\sum_\beta\log^+|\beta|=\mu$ for the reciprocal roots.
In each squarefree layer the monic integral polynomial has nonzero integral discriminant.
For $v=w_\beta\overline{w_\gamma}$ the difference $|1-\rho v|^2-\rho|1-v|^2$ equals $(1-\rho)(1-\rho|v|^2)$.
The reflected distance inequality in C1004 v5 is an equality across the circle and follows on the same side by adding $(1-|w_\beta|^2)(1-|w_\gamma|^2)$ to the squared normalized distance.
Thus the ordered off-diagonal product costs at most $d_0(d_0-1)|\log\rho|/2+2(d_0-1)\mu$ in negative logarithms for a layer of size $d_0$.
The diagonal costs at most $d_0\log D$.
Expanding at $\rho=1-1/D$ is absolutely convergent even for torsion roots.
Since $\sum d_0=D$, $\sum d_0^2\le D^2$ and $\rho^D\ge1/4$, Cauchy–Schwarz across layers costs a single factor $l$ in the squared estimate.
The change back to an exterior root of logarithmic modulus $y$ costs $e^{jy}-e^{-jy}\le2jy e^{j\mu}$, giving both bounds in (6).

After cancellation each changed factor of $J$ has circle modulus $|\beta|$ and its pole lies strictly outside the disk.
The series for each polynomial separately therefore gives $\sum |J_i|^2=e^{2\mu}$, including $J=1$ when $\mu=0$.
This verifies the extension of the factorization to repeated and reducible inputs.
In (7) the derivative costs $k e^\mu$ and the remaining convolution costs at most $e^\mu((\sum_{j\le k}|p_j|^2)^{1/2}+2\sqrt k)$, including the double roots at $a=\pm2$.
The bounds $\sum_{j\le k}|p_j|^2\ll kW^2$ and $k\le D$ suffice.
Since $J_0=1$, the first change contributes exactly $kc$ and yields (8).

### The two degree classes

For $e=0$ the lower outer terms start at order $n-1$, so (8) excludes a first integral change of $u$ at any earlier positive index.
Reciprocity and integral translation leave only the pair at $n-1,n+1$ between the endpoints.
At $n-1$ and $n$, (7) bounds $m=sa+b$ and $c$ by $O(W/\sqrt n)$ since the second convolution has just one earlier term.
At $k=2n-2$ at most three earlier terms each cost $O(W\sqrt n)$ before division by $k$.
I obtain $[z^k]P=\binom{s}{2}a^2+(s-1)ab+\mathbf1_{n=3}(sa+b)$.
The logarithm subtracts only $m^2/2$, giving (9).
For $n=3$ the linear contribution at index four is counted once, with no contribution from $cz^3(u^{s-1}-1)$.
For every nonzero integral $a$ the ratio of (9) to $s^2a^2$ tends uniformly to $-1/2$ since $m=o(s)$.
Even an arbitrarily large $b$ canceling $sa$ leaves this contradiction.

For $e=1$ the shift by $[Y^{s-1}]B/s$ kills that coefficient of the translated denominator and changes only $[z^n]u$.
All lower denominator terms have order at least $2n$, giving (10).
For $|a|\le2$, division by $L$ preserves the first change below $n$ and (8) excludes it.
For $|a|\ge3$, the linear correction to the formal root is $hc z^{n+1}/L$ because the factor $u$ cancels the $u^{-1}$ in the relative correction.
Quadratic corrections start at $2n+2$ or later.
Multiplication by $L$ leaves the correction only at $n+1$ modulo $z^{2n}$.
In the reciprocal polynomial $Lu$ of degree $2n+2$, the paired indices are $3$ and $2n-1$.
For $n=3$ these are $3,5$ and the correction is at $4$, so (11) survives without a bound on $c$.

### Uniform separation

For (12) the nonlinear exponential terms are majorized using $|d_j|\le2g^j$ and $\prod_{i<j}(1+2h/i)\le\exp(2h\sum_{i=1}^{j-1}1/i)$, with the product starting at one.
Multiplication by $L$ preserves the stated error since $|a|\le2g$ and $j-2\ge j/3$.
The linear coefficient follows from $a d_{j-1}=d_j+d_{j-2}$.
The relative error on scale $hg^j/j^2$ tends to zero by $hk\log(2k)=o(1)$.
For either sign of $\gamma$, the ratio bound $g^{-2}(1+g^{-2})<0.17$ gives a loss of at most $0.17\cdot5/3$ for $j\ge5$.
At three the opposing term costs at most $0.51$ of the first and $1+g^{-6}<1.004$.
These margins give the constants $0.70$ and $1.01$ in (13).
The ratio of the two comparison bounds is at most $20(1.01)/(6(0.70)g^2)<0.702$ at $k=5$ and decreases since $(k+1)/((k-1)g)<1$.

At $r_0=3/4$, (6) divided by $j$ gives a summable majorant $O(Wr_0^j/\sqrt j+\mu(r_0e^\mu)^j)$ through $D$.
The remaining terms are bounded by the geometric tail since $D/j<1$ and $r_0e^\mu<1$.
Exponentiating $h\log P=O(\eta)$ proves (14) by coefficient extraction on that circle.
Only $P^h$ needs this disk of analyticity.
In the convolution put $q=r_0g>1.96$.
For $j\le k/2$ the squared ratio in the sum is at most four, and the rest costs $O(k^2q^{-k/2})$.
The low coefficients are $1,-(1-h)a,(1-h)(1-ha^2/2)$.
The $hg^2$ part of their bound costs $O(\eta h g^k/k^2)$ since $k^2r_0^{-2}q^{-(k-2)}$ is bounded.
Absorbing these errors in (13) leaves $q^{k-1}\ll k^2\eta s$.
For $k\ge5$ the function $1.96^{k-1}/k^2$ increases, and its value at $2\log s$ divided by $s$ tends to infinity since $2\log(1.96)>1$.
Hence (15) gives $g^{n-1}\ll(\log s)s^{1/2+\log(4/3)}=o(s)$.
For $1\le j<n$, dividing the right side of the final coefficient test by $sj$ gives $O(\eta/\sqrt j+s^{-0.98}+g^{n-1}/s)=o(1)$.
Integrality below $n$ excludes a first change, and undoing the shift gives an integral constant in (3) from the original $U$.

### Rotations and strict records

The relation on the three rotated lifts has multipliers $\zeta_i^{-N}(\zeta_j^{-1}-\zeta_k^{-1})$, all nonzero.
Equality $x(\zeta_i z_*)=t$ requires $\zeta_i=1$ or $\zeta_i z_*=z_*^{-1}$, so for the two other rotations the affine difference is nonzero at the specified zero.
The binomials vanish only on the circle.
This exclusive zero and the full relation exclude proportionality of any pair.
Reversal makes the reciprocal roots integral, and taking minimum multiplicities gives a normalized gcd and quotients over the same cyclotomic field by uniqueness.
Division preserves the three directions and the exclusive zero.
Each original entry has measure $\mu$ at every embedding, and Jensen gives nonnegative measure for the common factor and the quotients.
The sum for the quotients is therefore at most $3\mu$ at every embedding.
One may choose $|z_*|<1$ from the reciprocal pair, so Jensen also detects strictly positive cost directly.
The coefficient field has relative degree one over the field of all roots of unity after compositum, regardless of the orders of the rotations.
C978 v8 thus gives (4) with $\min(1/100,\epsilon_1/3)$.
For $\mu>0$ monicity gives an off-circle root, and coprimality rules out simultaneous numerator and denominator vanishing at its inner value.
The argument needs just one such nonvanishing denominator.

Strict records have unbounded degree along a shrinking sequence by the finite coefficient bound in C933 v35.
Strict decrease and additivity force irreducibility, so $l=1$ in characteristic zero.
Below the strict Smyth threshold the nonzero root is different from one and the monic polynomial is reciprocal.
There are no fixed roots of inversion and the basis $1,C_1,\ldots,C_N$ gives the unique monic integral trace.
For any positive integer $n$, put $F=\mathbb Q(z_*)$ and $H=\mathbb Q(z_*^n)$.
If $H$ is proper, $\xi=\mathrm N_{F/H}z_*$ has smaller degree and $m(\xi)=\mu/[H:\mathbb Q(\xi)]>0$ because the extensions over each embedding of $H$ have equal root moduli.
Even equality with $\mu$ violates strict decrease.
Thus all conjugates have distinct $n$-th powers for every $n$, including arbitrarily large composite orders.
When both outer values vanish, the entire rotated orbit consists of distinct conjugates with the same $n$-th power, also for $B=0$.
The other case contradicts the uniform gap on the tail.
Consequently every representation there has $s<K\sqrt{2N\log(2N)}$, and $n=(N-e)/s\ge(N-1)/s$ proves (5) uniformly.

For fixed $n$ and bounded $l$ the threshold eventually holds since $D=2sn+O(1)$.
The even and odd decomposition at $n=2$ is unrestricted.
For a nonzero trace polynomial $V$, $(V\circ C_n)^\sharp(z)=V^\sharp(z^n)$ has unchanged measure by invariance of probability arclength under powering.
The gap conclusion retains its denominator hypothesis and (5) leaves large inner degrees open.

### Source evidence and limits

I found the recorded sources adequate for the applications.
Den09 supplies the Haar convention, and the local deduction from Hay59 uses the centered formula with integrable boundary zeros after removing any initial monomial.
It retains the leading coefficient and uses natural logarithms without degree normalization.
I checked the cited record reduction against the strict multiplicative inequality in Smy71.
I used the adopted three-polynomial theorem of [C978 v8](../../claims/Yin_C_G0978_v8.md#decision-gap).
The extraction condition in [R2671](Yin_R_G2671_v1.md#finding) is covered by the [C978 v7 decision](../../claims/Yin_C_G0978_v7.md#decision-increase) and [R2670](Yin_R_G2670_v1.md#finding), including generation, strict rank growth and simultaneous substitutions.
For v7 and v8 the texts before assessment history with LF endings and one final LF match the respective reviewed SHA-256 values.
I checked these interfaces using the retained evidence without a new audit of the original publications or a recursive review of the extraction proof.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1019 v5 context](../../claims/Yin_C_G1019_v5.md#origin) | I distinguished the polynomial comparison from the affine rotation argument. |
| [Finding](#finding) | [C1019 v5 statement](../../claims/Yin_C_G1019_v5.md#statement) | I checked (1) through (5), both degree classes, multiplicities and all uniformity and denominator conditions. |
| [Finding](#finding) | [First change](../../claims/Yin_C_G1019_v5.md#coefficients) | I checked the contradiction sequence, the layer sum in (6), the analytic quotient and (7)–(8). |
| [Finding](#finding) | [Divisible degree](../../claims/Yin_C_G1019_v5.md#multiple) | I checked the three earlier indices, cancellation of the first coefficient and the collision in (9). |
| [Finding](#finding) | [Linear factor](../../claims/Yin_C_G1019_v5.md#one) | I checked the rational shift, integrality below the middle coefficient, (10) and the paired indices in (11). |
| [Finding](#finding) | [Separation](../../claims/Yin_C_G1019_v5.md#separation) | I checked (12)–(15), the two convolution tails and the final first coefficient test uniformly in the linear coefficient. |
| [Finding](#finding) | [Gap and records](../../claims/Yin_C_G1019_v5.md#rotation) | I checked common division, embedded costs, the alternative at a trace zero and the deduction of (5). |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the probability Haar convention in arXiv:0905.0604v1, Section 1, pages 1–2. |
| [Finding](#finding) | [One-variable formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the audit deduction with the leading coefficient, multiplicities and zeros at zero. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked centered Jensen in the TIFR electronic edition, Part I, Section 1.2, pages 3–4, (1.2), including boundary zeros. |
| [Finding](#finding) | [C1004 v5](../../claims/Yin_C_G1004_v5.md#moments) | I checked the distance and discriminant estimates with a common radius for all layers and tracked the dependence on their number. |
| [Finding](#finding) | [Hun74](../literature/Hun74/readme.md#primitive-products) | I checked the primitive product input of C1004 v5 over the integers using Lemma III.6.11, pages 162–163. |
| [Finding](#finding) | [C475 v1](../../claims/Yin_C_G0475_v1.md#statement) | I checked the normalized exterior factors and the local extension to an arbitrary list including the empty list. |
| [Finding](#finding) | [C1019 v1 comparison](../../claims/Yin_C_G1019_v1.md#statement) | I checked the polynomial outer case as context only. |
| [Finding](#finding) | [C1019 v4](../../claims/Yin_C_G1019_v4.md#rotation) | I checked (9) with the full trace polynomial and the actual nonvanishing denominator at one zero. |
| [Finding](#finding) | [C978 v8](../../claims/Yin_C_G0978_v8.md#statement) | I checked the hypotheses of (1), the maximum over embeddings, relative degree one and exclusion of zero cost. |
| [Finding](#finding) | [C978 v8 common factors](../../claims/Yin_C_G0978_v8.md#scope) | I checked normalized division, integrality and persistence of the exclusive zero. |
| [Finding](#finding) | [C978 v8 adoption](../../claims/Yin_C_G0978_v8.md#decision-gap) | I checked the selection of the uniform gap and its extraction input. |
| [Finding](#finding) | [R2671](Yin_R_G2671_v1.md#finding) | I checked the coverage of the three directions and the precise condition concerning the later extraction. |
| [Finding](#finding) | [C978 v7](../../claims/Yin_C_G0978_v7.md#statement) | I checked the required rank increase, generation and order limits at the interface with C978 v8. |
| [Finding](#finding) | [C978 v7 substitutions](../../claims/Yin_C_G0978_v7.md#cone) | I checked the scope of the simultaneous substitutions required in that reduction. |
| [Finding](#finding) | [C978 v7 adoption](../../claims/Yin_C_G0978_v7.md#decision-increase) | I checked the adopted extraction and its selected evidence. |
| [Finding](#finding) | [R2670](Yin_R_G2670_v1.md#finding) | I checked the reviewed input and coverage of the condition in R2671. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-u001) | I checked the Kronecker criterion used in C978 v8 for a nonzero algebraic integer in arXiv:math/0701397v2, page 322. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked (9), all lower-degree competitors, irreducibility and preservation of degree for every positive power. |
| [Finding](#finding) | [C231 v1](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | I checked the embedding count in (17)–(19) and applied the single degree drop to strict minimality. |
| [Finding](#finding) | [C1019 v1 trace](../../claims/Yin_C_G1019_v1.md#records) | I checked the conversion to a monic integral trace of half the degree and simple lifted roots. |
| [Finding](#finding) | [Smy71 U001](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the published theorem on page 169 for the monic irreducible record below the strict threshold. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the recorded inspection scope on pages 169–175 and the qualification concerning the constant endpoint. |
