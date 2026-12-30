---
author: Yin
---

# Independent review of the field and residue bounds for full trace lifts

## Finding

At 2026-12-30T11:58 UTC I found **no mathematical gap** in the [statement of C992 v12](../../claims/Yin_C_G0992_v12.md#statement), its complete argument through (12) or its conditional application to selected records.
I reviewed the working file with SHA-256 `CAC948481FB2542D9AD0B2F13FDB452858E078F916FFB0CCD8F795B8561AF11B`.
Sheng Yin is the human author of this review.
I was the delegated Codex reviewer in a fresh isolated context and took no part in developing or repairing the proof.
I received the fixed input, mathematical objective, startup facts and review questions.
I formed my initial findings from the candidate and the relevant mathematical arguments of its inputs with assessment histories withheld.
I then checked the selected input decisions, earlier findings and source evidence at the interfaces used below.
This review makes no Task decision.

### The grid and the minimum

The trace sums are rational integers by Galois invariance and integrality of the roots and their inverses.
Reduction counts all multiplicities, and the first $r$ period differences form an invertible Vandermonde system on the distinct visible residues.
Its unknowns are $m_z(z^T-1)$, so every visible residue lies on the grid even for a nonminimal period.
Since $p\nmid T$, the integral cyclotomic power basis and separability of $X^T-1$ modulo $p$ give unramified reduction in $F_0$ with distinct grid points of unchanged orders.
Changing the residue field embedding applies a Frobenius power and preserves multiplicities.
At each prime above $p$ exactly $r$ points are visible, and transitivity on primitive roots of each represented order transports a witnessing prime in $F_0$ to one for any point of that order.
Lying over gives the asserted union in $L$.

The trace congruence with the lifted multiplicities already holds modulo the contracted prime in $F_0$.
Its extension locally at $\mathfrak P$ gives the full ideal $p\mathcal O_{L,\mathfrak P}=\mathfrak P^{e_{\mathfrak P}}\mathcal O_{L,\mathfrak P}$.
Summing against $\xi^{-j}$ over one period picks out $T m_{\xi\bmod\mathfrak P}$, proving (9) through that exponent.
Thus the visible entries are units and every other entry contains the full local factor of $p$.

The absolute norm of a principal fractional ideal gives (8) with both members of each complex pair counted.
In particular $\sum_{\mathfrak q\mid\ell}e_{\mathfrak q}\log\mathrm N\mathfrak q=[L:\mathbb Q]\log\ell$ in $L$.
Each prime over $p$ in $F_0$ occurs $T-r$ times in the prescribed ideals.
Consequently the excess of the normalized resultant over $-r\log p$ is the sum of the normalized log norms of the integral ideals $(\gamma_\xi)/(\mathfrak a_\xi\mathcal O_L)$.
It vanishes exactly in (2).
For attainment in C992 v10, taking radicals of generators of principal powers gives the required ideals by equality of prime exponents.
The unit adjustment modulo $pT$ preserves every prescribed prime power after extension, and the differences from the polynomial values are divisible by the full interpolation denominator $T$.
One can take $B=1$ for the free minimum.
The further prescription in that construction requires local units over divisors of $T$.
The estimates in v12 use the actual congruences in (1) without imposing that extra assumption.

### Conjugates over the field of the prescribed values

In the Galois overfield, $\tau$ fixes both the trace polynomial and $B$, as well as each evaluation point.
The difference at every index therefore belongs to both $(p)$ and $(T)$, whose intersection is $(pT)$.
Each nonzero difference contributes at least $\log(pT)$ in the embedding mean.
For $s>0$ the arithmetic-geometric mean on the moved indices cancels this cost against the normalization $pT$ and gives $\log s\le\mathbb E_\sigma\log(L_\sigma+L_{\sigma\tau})$.
The product $(1+L_\sigma)(1+L_{\sigma\tau})$ bounds the sum, and right composition permutes the embeddings of the overfield.
Equal extension counts give the bound $2V_E$ even when $L/k$ is nonnormal.
The bound $s\le e^{2V_E}$ includes $s=0$, and each value outside $k$ moves with probability at least one half, proving (3).
The strict modulus hypothesis makes every difference smaller than $pT$ at every embedding, forcing it to vanish.
For a value in $k$, equality of the extended ideals descends because each prime exponent on both sides scales by the same positive relative ramification index.

### Sampling and determinant estimates

Fix the witness as a function of the initially uniform $\xi$.
The two units at that same prime give a unit diagonal for $C$.
The exclusions force all entries above the diagonal into the local ideal $(p)$, so every outcome has nonzero determinant.
Each earlier index forbids at most $r$ points, leaving at least $H=T-(n-1)r>0$ choices at each step.

Given $\xi$ and the history strictly before the later of two distinct draws, the new point $x$ is uniform on the allowed set.
For $i<j$ the entry index is $\xi\lambda_i/x$, and for $i>j$ it is $\xi x/\lambda_j$.
Both maps are injective on the allowed set, so every conditional point mass is at most $1/H$.
All later draws have total conditional probability one and leave that index fixed.
The common diagonal index has unconditional point masses at most $1/K_D$.
Summing the resulting bounds for a fixed nonnegative function gives (10) separately in each column, without any independence assumption.

For a term $aX^v$ the factors are $\lambda_i^{-v}$ and $a\xi^{-v}\lambda_j^v$.
The alternative factorization also lifts entrywise to $C=UV+TZ$ over $\mathcal O_L$.
It is a factorization modulo the entire ideal $(T)$.
Ranks over individual residue fields alone would lose the higher powers.
Over $L$ more than $b$ columns from $UV$ are dependent.
Multilinearity therefore gives order at least $(n-b)_+\operatorname{ord}_\ell(T)e_{\mathfrak q}$ at each $\mathfrak q\mid\ell\mid T$, including ramified primes.

For each fixed $\mathfrak P\mid p$, (10) applied to its size-$r$ set bounds the expected number of columns meeting it by $nrA_n$.
This average includes outcomes where $\mathfrak P$ is the witness.
Each remaining column contributes $e_{\mathfrak P}$ to the order bound by integrality of $D$ and (9).
Summing with the norm weights gives (11) since the two prime sets are disjoint and every other contribution is nonnegative.
The bound remains valid for $rA_n>1$.

At each embedding the determinant modulus is at most the product of the positive column sums.
Each expected sum is at most $A_nM_\sigma(D)pT L_\sigma$ by (10).
Applying log concavity separately, then averaging over embeddings and subtracting (11) divided by $n$, gives
$$
 V_E+h_D\ge -\log A_n-rA_n\log p
             -\bigl(1-(n-b)_+/n\bigr)\log T.
$$
This is (5), including $b=0$, $b\ge n$ and $n=1$.
For $r=0$ every $K_D$ vanishes, and for $T=1$ with $K_D>0$ only $n=1$ is allowed.

### Uniformity and the constant in (6)

The coefficient ceiling from the constant two gives finiteness at bounded degree.
Strict decrease and additivity give irreducibility and unit end coefficients eventually.
Smyth's strict threshold gives reciprocity, and inversion has no fixed root.
If $\mathbb Q(\alpha^j)$ were a proper subfield, all extensions of each of its embeddings would give $\alpha$ the same modulus.
The relative norm would have smaller degree and positive total measure at most $\mu$, contradicting strict decrease even at equality.

I checked the two uniform estimates from C992 v10 with $x=W/d$.
The discriminant deficit $\delta$ tends to infinity by C933 v233.
If $r_0$ counts all distinct residues, multiplication by $P'$ modulo $P$ has nullity at least $d-r_0$ after reduction, and $r_0-r\le d/p$.
Hence $\delta\le x+\log(d/p)+(\log p)/p\le x+O_c(1)$.
At multiplicity index and precision one in C904 v302, the selected visible residues give the two quantities $x$ and at least $xr/K$ by Cauchy–Schwarz.
Dividing by $tx$ for fixed $t$ and then letting $t$ grow gives $r/K\to0$.
For $p\le d^2$ one has $K\ge r\ge d/(2\log d)$ eventually.
For $p>d^2$ the discriminant estimate gives $r>d/2$ and $K/d\to\infty$.
In (18) of v10 the divided derivatives remove all factorials, and $\sum_{j=0}^{h-1}(2j+1)=h^2$.
For fixed $h$ the resulting upper limit of $W/(K\log K)$ is at most $1/(2h)$ in this second range.
Thus $W=o(K\log K)$ in both ranges, and separating $K\le W$ from $K>W$ gives $W/K=o(\log W)$.

For the period estimate, division by the gcd $J$ makes the two quotients coprime, so the kernel consists of multiples of $\bar P/J$ and has dimension $\deg J\ge r$.
Extra invisible common roots can only increase the nullity.
Lifting a completed kernel basis gives a change of columns with determinant prime to $p$ and at least $r$ transformed columns divisible by $p$.
Thus $p^r$ divides the resultant, which is nonzero since no root of $P$ is torsion.
The monic root product is bounded in modulus by $2^d e^{T\mu}$, whence $T/W\ge(1-d\log 2/W)/\mu\to\infty$.

The floor has negligible relative effect on $n\sim T\log W/(3W)$.
Since $W\le(p/c)\log p$, we have $(n-1)r/T\le\log W/(3\log p)\le1/3+o(1)$ uniformly with no upper bound on $p/d$.
Thus $WA_n\le o(\log W)+(1/3)/(2/3-o(1))\log W$ under the stated visibility hypothesis.
In (5) the first term is at least $\log W-\log\log W-O(1)$ and the second costs at most $(1/2+o(1))\log W$.
Subtracting the assumed $o(\log W)$ cost leaves $(b/n)\log T\ge(1/2-o(1))\log W$, giving $1/6$ in (6) at this single matrix size.
For $D=1$ we have $K_D=K$, $h_D=0$ and $\log\log d=o(\log W)$.
With $u=T/W$ the scale in (6) divided by $\log W$ is $u/(1+\log u/\log W)\ge u/(1+\log u)\to\infty$.

### The inverse and other constant prescriptions

Full support gives the unique inverse multiple with values $d_\xi=p/\gamma_\xi$.
Integral coefficients make these values integral, bounding the orders of $\gamma_\xi$ by those of $p$.
Together with (9) and integrality this forces (2).
Conversely (2) gives the orders in (12), and the inverse Fourier formula for the coefficients divides by a local unit at primes above $p$.
Away from $p$, multiplication by $E$ on the free local quotient has determinant $\prod_\xi\gamma_\xi$ by evaluation over $L$.
It is a local unit, so the adjugate applied to the constant $p$ and divided by this determinant gives integral coefficients.
This includes all primes over $T$ even with repeated roots after reduction and gives the full order $\operatorname{ord}_{\mathfrak q}(T)$ as a lower bound for each Fourier sum.
Local integrality everywhere proves global integrality.

The inverse values are units away from $p$ and have unit set exactly complementary to visibility at each prime above $p$.
Multiplication of (1) by those integral values gives the constant prescription, yet $K_{D_0}=0$.
For another such multiplier with $K_D>0$, each difference $Y_\xi-p$ on $\Omega_D$ is nonzero by its witness and divisible by $T$.
At each fixed prime above $p$ at least $K_D-r$ indices also contribute the full local power of $p$.
This lower bound remains valid when $K_D<r$.
The mean log norm over $\Omega_D$ is therefore at least $\log T+(1-r/K_D)\log p$.
Adding $\log(K_D/(pT))$ to this lower bound gives $\log K_D-r\log p/K_D$.
The arithmetic-geometric mean, $K_D\le T$ and $M_\sigma(D)\ge1$ bound this by $V_E+h_D$, proving (7) independently of (2).

### Selected records and evidence limits

With $G=1-X^T$ and $g=d/2$, the trace series gives the integral numerator $A=(PE-G(dP-XP'))/p$ by periodicity at every coefficient.
At every embedding $pA^\sigma(\alpha)=G(\alpha)\alpha P'(\alpha)\ne0$ for every root of $P$.
Hence the quotient by $PG$ represents all $d/2$ inverse pairs and has no further nonzero nontorsion poles.
The finite coefficient maxima are one since $(PG)(0)=1$.
The four kernel sums with nonnegative weights in v10 give $H_E\le\log 4+4V_E$ by centered Jensen, allowing boundary poles.
The reflected kernel estimate with parameter $g/p$ bounds the mean of $\log^+|(XP'/P-g)/p|$ by $\log(1+g/p)$.
Thus the joint height is at most $\mu+H_E+\log 3+2\log(1+g/p)\le4V_E+O_c(1)$.
Under the selection (1) of C904 v310, the proposed target would make both $e^{8H}$ and $e^{12H}$ equal to $(\log d)^{o(1)}$, while both left sides in its (2) grow like $\log d$.
The target also gives the exceptional count in the final paragraph by (3).
The argument leaves the field degree unrestricted and supplies no construction attaining that target for dense prescriptions.

I found the source evidence adequate for these uses.
The four direct source units fix the total measure, probability Fourier transform, ideal valuations and resultant product.
In particular the characters $j\mapsto\sigma(\xi)^j$ give Fourier coefficients $\sigma\gamma_\xi/(pT)$.
I used the recorded source inspections at statement and applicability depth without re-auditing original external proofs.
The mathematical texts of C992 v10, C933 v35 and C904 v310 before assessment history, each through its final prose newline, match the digests in R2871, R1890 and R2866 respectively.
I relied on their independent coverage for the indicated input results and checked the applications here.
I did not repeat every upstream proof or assess the research strategy or completion of the unrestricted problem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Full grid question](../../claims/Yin_C_G0992_v12.md#origin) | I checked the scope of the earlier prescription and the remaining unit adjustment problem. |
| [Finding](#finding) | [C992 v12](../../claims/Yin_C_G0992_v12.md#statement) | I checked (1) through (7), the matrix alternative, field quantifiers and sequence hypotheses. |
| [Finding](#finding) | [Local conditions](../../claims/Yin_C_G0992_v12.md#local) | I checked (8) and (9) with absolute norms and full ramification exponents. |
| [Finding](#finding) | [Conjugates](../../claims/Yin_C_G0992_v12.md#field) | I checked the movement count, the strict bound and descent of the ideals. |
| [Finding](#finding) | [Sampling](../../claims/Yin_C_G0992_v12.md#sample) | I checked the unit diagonal, the two conditional distributions and the column estimate (10). |
| [Finding](#finding) | [Finite primes](../../claims/Yin_C_G0992_v12.md#finite) | I checked the factorization over the quotient ring and the separate contributions of all primes in (11). |
| [Finding](#finding) | [Embeddings](../../claims/Yin_C_G0992_v12.md#arch) | I checked the logarithm of each column sum and the cancellation giving (5). |
| [Finding](#finding) | [Record bound](../../claims/Yin_C_G0992_v12.md#records) | I checked the kernel dimension, period growth, admissible floor and uniform constant in (6). |
| [Finding](#finding) | [Cyclic inverse](../../claims/Yin_C_G0992_v12.md#inverse) | I checked both directions of the equivalence, (12) and integrality at the divisors of the period. |
| [Finding](#finding) | [Other multipliers](../../claims/Yin_C_G0992_v12.md#constant) | I checked nonvanishing, divisibility and the normalization giving (7). |
| [Finding](#finding) | [Application](../../claims/Yin_C_G0992_v12.md#limits) | I checked the selected record contradiction and the scope left open for dense prescriptions. |
| [Finding](#finding) | [C992 v10](../../claims/Yin_C_G0992_v10.md#statement) | I used the full grid in (5) and (7) through (10) with arbitrary permitted periods and fields. |
| [Finding](#finding) | [Period and visibility](../../claims/Yin_C_G0992_v10.md#period) | I checked the Vandermonde system, reduction of the grid, (12) and the union over primes. |
| [Finding](#finding) | [Full grid values](../../claims/Yin_C_G0992_v10.md#values) | I checked the derivative factor $T$ in (13) and the interpolation denominator in (14). |
| [Finding](#finding) | [Ideal norms](../../claims/Yin_C_G0992_v10.md#norm) | I checked (15) and (16) with support of size $T$ and the equality condition. |
| [Finding](#finding) | [Uniform estimates](../../claims/Yin_C_G0992_v10.md#loss) | I checked divergence after (17) and both prime ranges for the second estimate of (5). |
| [Finding](#finding) | [Unit congruences](../../claims/Yin_C_G0992_v10.md#units) | I checked the unit product construction at modulus $pT$. |
| [Finding](#finding) | [Prescribed values](../../claims/Yin_C_G0992_v10.md#minimum) | I checked principalization, the unit hypotheses at divisors of $T$ and integral interpolation. |
| [Finding](#finding) | [Integral bound](../../claims/Yin_C_G0992_v10.md#circle) | I checked the factor four in (10) and the earlier monomial obstruction (11). |
| [Finding](#finding) | [Trace numerator](../../claims/Yin_C_G0992_v10.md#scope) | I checked integrality, noncancellation and the height estimate for the pair with denominator $PG$. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked the strict minimum in (9), eventual reciprocity and the degree of every positive power. |
| [Finding](#finding) | [C904 v310](../../claims/Yin_C_G0904_v310.md#statement) | I checked the selection in (1), the joint height, the pole count and both alternatives in (2). |
| [Finding](#finding) | [Selected degree comparison](../../claims/Yin_C_G0904_v310.md#conclusion) | I checked the use of (1) to obtain the uniform alternatives for variable height. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I used the total natural logarithm including the leading coefficient in arXiv v1, §1, pp. 1–2. |
| [Finding](#finding) | [San20 U001](../literature/San20/Yin_U001.md#finite-abelian-fourier-algebra-norm) | I checked the average on the group and the sum on its dual in arXiv v5, §1, pp. 1–2. |
| [Finding](#finding) | [BGH21 U001](../literature/BGH21/Yin_U001.md#normalization) | I used integer ideal exponents and the absolute residue field norm in arXiv v5, §2, p. 4. |
| [Finding](#finding) | [JT26 U001](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the root product for the monic first polynomial in arXiv v1, §2, pp. 5–10. |
| [Finding](#finding) | [Bel17 U001](../literature/Bel17/Yin_U001.md#bel17-u001) | I used the full cyclotomic integer ring on pp. 6–7 for the reduction in v10. |
| [Finding](#finding) | [Mil22 U001](../literature/Mil22/Yin_U001.md#cyclotomic-degree) | I used Theorem 5.10 on pp. 83–84 for transitivity at each represented order. |
| [Finding](#finding) | [Smy71 U001](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold on p. 169 for the eventual record reduction. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked centered Jensen in Part I, §1.2, (1.2), including boundary zeros. |
| [Finding](#finding) | [Sut18](../literature/Sut18/readme.md#discriminant) | I used finiteness of the ideal class group in Corollary 14.18 on p. 8 for the attainment argument. |
| [Finding](#finding) | [C933 v233](../../claims/Yin_C_G0933_v233.md#statement) | I checked the hypotheses for divergence of the discriminant deficit in (1). |
| [Finding](#finding) | [C904 v302](../../claims/Yin_C_G0904_v302.md#statement) | I checked the single prime specialization of (1) at multiplicity index and precision one. |
| [Finding](#finding) | [C230 v1](../../claims/Yin_C_G0230_v1.md#direct-confluent-vandermonde) | I checked the Taylor cancellation in (2) for the divided derivatives used in (18) of v10. |
| [Finding](#finding) | [C992 v1](../../claims/Yin_C_G0992_v1.md#circle) | I checked the reflected kernel comparison in (10) with $q=g/p$. |
| [Finding](#finding) | [R2871](Yin_R_G2871_v1.md#finding) | I used the independent coverage of the v10 grid, minimum, uniform bounds and integral numerator. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I used the independent finding on the record reduction in C933 v35 (9). |
| [Finding](#finding) | [R2866](Yin_R_G2866_v1.md#finding) | I used the independent finding on the selected record alternatives for arbitrary coefficient fields. |
