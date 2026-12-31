---
author: Yin
---

# Independent review of the signed power sum rank bound in C1004 v33

## Finding

At 2026-12-31T03:20 UTC I found no mathematical gap in the finite bound (2), its consequences (3), or the rational approximation conclusions (4) and (5).
I reviewed the entire working candidate `mathematics/claims/Yin_C_G1004_v33.md` with SHA-256 `1921B3C4FAA3DB3B3C24B79D0BD614F0037874968FB89B5E81E7D8C0645286BE`.
The hash identifies the bytes inspected before any subsequent assessment or edit.

Sheng Yin is the human author of this record.
I reviewed the proof as a separate Codex agent in a fresh isolated context and took no part in developing it.
The assignment identified the candidate, the broader objective and earlier adoptions.
I formed my initial finding from the proof and the mathematical content of the cited inputs before consulting their decision and source inspection records.
I used no development dialogue, author defense or earlier review as proof evidence.

### Compression and the choice of a layer

For $s$ distinct nonzero bases the determinant on indices $1,\ldots,s$ is the Vandermonde product times the product of the bases, up to sign.
Thus some $V_j$ with $1\le j\le r$ is nonzero.
The minimum $a$ is taken over all positive indices of nonzero values, so $h=p^a$ divides every such index and at least one quotient is prime to $p$.
Comparing $V_j$ with $\zeta^j V_j$ on all positive indices forces equal coefficients around each full orbit of length $h$.
Two bases have equal $h$-th powers exactly when they belong to the same orbit.
Division by $h$ therefore leaves the original nonzero integer weight once per orbit, including when $h=1$.

The divisor formula in v22 gives (6) by separating the first power of $p$ from higher powers.
The first sum at any index equals its value after removing all powers of $p$ from that index.
At step $t<a$, the observations $p^{-t}V_{p^t j}$ vanish for $p\nmid j$, so that sum vanishes on the whole current interval.
Restriction to multiples of $p$ and division by $p$ retain exactly $a_{p^{t+1}m}$ through $\lfloor N/p^{t+1}\rfloor$.
The totient ratio is at least $h/2$, and the divisors $hb$ for $b\mid m$ give $\sigma(hm)\ge h\sigma(m)$.
Since $h\le r$ under the contrary bound, $N'\ge N/(2h)$, $D'\le4N'/\delta$, and both $p^K r'$ and $E'/p$ are at most $N/(64h)\le N'/32$.

On indices prime to $p$, the two changed prime power terms have coefficients $p^k$ and $-p^k$ at exponents $k$ and $k+1$.
This identity is linear in the signed weights.
A nonzero integer weight at exponent $i\ge1$ covers at most two adjacent costs, with ratio at most $(p+1)/(p-1)\le3$ to its totient cost.
Thus the minimum $p^kL_k$ is at most $12N'/(\delta K)\le 3N'/50<N'/16$.
Multiplication by $1-\zeta_p^j$ gives consecutive agreement with at most $4r'+2L_k\le N'/(4p^k)$ bases, so the floor in the length is harmless.
Powers and rotations preserve nontorsion, and uniqueness separates it from torsion.
This proves (8) at the one selected $k$.

### Divisibility at a single extending layer

At any prime above $p$ in the indicated number field, $v=\nu_{\mathfrak p}/e$ gives $v(p)=1$.
Powering multiplies valuations by a positive integer and rotation adds zero.
Uniqueness after multiplication by $1-\zeta_p^j$ therefore separates the nonnegative and negative valuation parts even if bases coalesce within a part.

For $W_j=Y_{p^{k-1}j}$, projection of the multiplied identity onto a class $A$ retains precisely (10) times the same factor.
A cycle of length $t$ would make $\lambda^{p^t-1}$ torsion and hence $\lambda$ torsion.
After collecting equal bases, (10) has integral coefficients and vanishes off the multiples of $p$.
Rotation invariance of its coefficients gives full orbits, each contributing zero or $p$ times an integer times a power of a locally integral base.
Thus (10) lies in $p\mathcal O$ at every positive index.
In an ordering with predecessors first, the terms $W_C(pj)$ already lie in that ideal for every $j$, proving the same for $W_A(j)$.
This also covers cancellation of all terms of $W$.

In the residue field integer coefficients are fixed by Frobenius, so $\overline{Y_j}^{\,p^{k-1}}=\overline{W_j}=0$ gives $Y_j\in\mathfrak m$, including $k=1$.
This step requires only injectivity of Frobenius in a field and allows ramification.
For the negative valuation bases, $Z_j=S'_j-Y_j$ is locally integral through $N'$.
Each reciprocal $\beta_i^{-1}$ lies in $\mathfrak m$, so every nonconstant coefficient of the annihilating shift polynomial lies there too.
Its constant coefficient is one, and for $j\le N'-s$ all the required forward values are integral.
Hence $Z_j\in\mathfrak m$ there, also for the empty negative part.
Since $s\le r'$ and $\mathfrak m\cap\mathbb Z=p\mathbb Z$, this proves (9) through the claimed endpoint.

### Frequency count and size estimates

Interchanging the finite divisor sums gives (11), with the absolute cost bounded by summing $b$ over all divisors of each order with weight $|u_m|$.
For $b\le N'-r'$ every divisor occurs in (9), so inversion gives $p\mid b e_b$.
For $p\nmid b$ a nonzero $e_b$ thus costs at least $pb$.
On the coprime indices of this prefix only those $b$ occur, and their full sets of roots of unity use at most $E'/p$ frequencies in total.
After multiplication the count is at most $2r'+2E'/p\le N'/8\le N'-r'$.
Separation now forces vanishing at every positive index prime to $p$, contradicting the quotient attaining the minimum valuation.
For empty torsion support, the original agreement already forces $r>N$ by the same determinant.

The elementary binomial argument in v32 bounds $\vartheta$ above by dyadic summation and below by the central coefficient estimate with higher powers costing at most $\sqrt x\log x$.
Thus $\vartheta(Cx)>\vartheta(x)$ for sufficiently large $x$ and $C>c_2/c_1$, with an enlarged constant covering bounded $x\ge2$.
The prime chosen in (2) is then at most $64C(1+E/N)$.

For an occupied order only the prime two can contribute a factor above one to $m/\varphi(m)^2$, giving $m\le2D^2$.
The factorial argument bounds the mean logarithm in the normalized harmonic distribution by $4\log(2x)$ since $1/(p-1)\le2/p$.
At least half its mass lies at integers up to $(2x)^8$, whose harmonic sum is $O(\log(2x))$.
For $x=\max(2,\log(2m))$ the logarithm of the remaining product is at most $2\log m/(x\log x)$, uniformly bounded.
It follows that $\sigma(m)/\varphi(m)\le(m/\varphi(m))^2\ll J(\max(1,D))^2$.
Summing gives (13), also when $D=E=0$, and $D/N\le1/\delta$ gives (3) with the stated exponent.

### Rational approximation and source scope

The common nonzero constant term allows formal division, and $-z\,d/dz$ preserves the precision modulo $z^{N+1}$.
The coefficient from a root $x$ of a linear factor in the signed logarithmic derivative is $x^{-j}$.
Subtracting the contributions of $B$ and $P$ from that of $A$ gives zero through $N$.
Cyclotomic irreducibility makes the orders constant on each primitive class, and inversion permutes that class, giving the sign $a_m=-w_\zeta$.
The remaining distinct inverses are nonzero algebraic nontorsion bases with signed integer coefficients.

If all nontorsion weights vanish, a nontorsion root of $B$ would also be a root of $A$, contradicting coprimality.
Thus $A$ contains precisely the nontorsion roots of $Q$ with their multiplicities.
In $A=\alpha Q A_0$ and $B=\beta B_0$ the products are primitive, so the rational scalars are integers and their absolute values are the contents.
At zero, $Q(0)\ne0$ cancels and all cyclotomic constant terms have absolute value one, giving $|\alpha|=|c||\beta|$.
Joint primitivity forces $|\beta|=1$.
The leading coefficient contribution to $m(A)$ therefore includes both $\log|c|$ and $\log|\operatorname{lc}Q|$, exactly as for $P$, and $m(B)=0$.

Under (5), the triangle inequality for the torsion orders gives $D\le d+\deg A+\deg B\le2d$ eventually.
With $\delta/2$, (3) gives a lower bound of order $dJ(d)^{-2\lceil400/\delta\rceil}$ for nonempty support since $N\ge\delta d$ and $J(2d)\ll J(d)$.
The distinct root count in (5) bounds this support from above even for repeated roots of $Q$, giving the required contradiction.

I checked the selected decisions of v22, v31 and v32 for the cited sections and found the recorded source evidence sufficient for the uses below.
I accepted the recorded valuation convention, cyclotomic facts, content lemma and one-variable root formula within those scopes without a new inspection of the original source proofs.
The height issue recorded in Den09 does not affect the total measure formula.
The prime estimate uses the elementary proof in v32.
This intermediate review establishes no general linear rank estimate for unbounded $E/N$, construction of an approximation, or Task verdict.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1004 v33 motivation](../../claims/Yin_C_G1004_v33.md#origin) | I checked the comparison and the role of integer weights in the two divisibility arguments. |
| [Finding](#finding) | [C1004 v33 statement](../../claims/Yin_C_G1004_v33.md#statement) | I checked the hypotheses, strict bound for every eligible prime, asymptotic constants and both approximation cases. |
| [Finding](#finding) | [Common prime power](../../claims/Yin_C_G1004_v33.md#compression) | I checked the minimum over the full sequence, orbit weights, iteration of (6) and all bounds in (7). |
| [Finding](#finding) | [Choice of layer](../../claims/Yin_C_G1004_v33.md#layer) | I checked the two adjacent costs, floor and count extending (8) at one layer. |
| [Finding](#finding) | [Local reduction](../../claims/Yin_C_G1004_v33.md#reduction) | I checked the class projection and induction, Frobenius, the negative valuation recurrence and the endpoint in (9). |
| [Finding](#finding) | [Divisor cost](../../claims/Yin_C_G1004_v33.md#euler) | I checked inversion, divisibility of the retained coefficients and the final contradiction by frequency count. |
| [Finding](#finding) | [Uniform estimate](../../claims/Yin_C_G1004_v33.md#size) | I checked the prime interval, harmonic weights, large prime factors and passage from (13) to (3). |
| [Finding](#finding) | [Rational approximation](../../claims/Yin_C_G1004_v33.md#application) | I checked the signed logarithmic derivative, content, total measure, exponent in (5) and stated limitations. |
| [Finding](#finding) | [C1004 v31 determinant](../../claims/Yin_C_G1004_v31.md#rank) | I used uniqueness on consecutive positive indices for distinct nonzero bases, including after powers and rotations. |
| [Finding](#finding) | [C1004 v31 logarithmic derivative](../../claims/Yin_C_G1004_v31.md#integral) | I checked the formal coefficient calculation for the present product and denominator with nonunit content allowed. |
| [Finding](#finding) | [C1004 v22 Ramanujan sums](../../claims/Yin_C_G1004_v22.md#sums) | I checked the divisor and prime power formulas, integrality and invariance for coprime powers. |
| [Finding](#finding) | [C1004 v32 comparison](../../claims/Yin_C_G1004_v32.md#statement) | I checked the logarithmic loss for the earlier nonnegative input as context only. |
| [Finding](#finding) | [C1004 v32 differences](../../claims/Yin_C_G1004_v32.md#layers) | I checked the index difference and the doubling of the frequency count for signed input. |
| [Finding](#finding) | [C1004 v32 classes](../../claims/Yin_C_G1004_v32.md#orbits) | I checked projection modulo roots of unity and acyclicity for one prime without assuming extension at earlier layers. |
| [Finding](#finding) | [C1004 v32 prime sums](../../claims/Yin_C_G1004_v32.md#growth) | I checked both elementary bounds for the sum of logarithms of primes used to select a prime. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I used the one-variable natural logarithm formula including the leading coefficient and unit-circle zeros in Section 1 of the preprint. |
| [Finding](#finding) | [BGH21 U001](../literature/BGH21/Yin_U001.md#normalization) | I checked the conversion from the prime ideal exponent to the valuation with value one at the rational prime in the recorded v5 convention. |
| [Finding](#finding) | [Bel17 U001](../literature/Bel17/Yin_U001.md#bel17-u001) | I used the factorization, integrality and irreducibility over the rationals for every positive order on pages 3 and 6–7. |
| [Finding](#finding) | [Hun74 primitive products](../literature/Hun74/readme.md#primitive-products) | I checked Lemma III.6.11 over the integers for the products remaining after scalar extraction. |
