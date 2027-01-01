---
author: Yin
---

# Independent review of the two finite quotient bounds in C1028 v11

## Finding

I found no mathematical gap in (1), (2) or the exclusion of (4) on the stated tail.
The first bound requires $WB^{s-1}<M$.
The second holds for every $T\ge 1$, including periods sharing prime factors with $M$.
The exclusion assumes both the short relation at $\alpha$ and the sparse multiple of $C$, which can be different polynomials.
This intermediate result leaves the existence of such data for general $P$ open and gives no Task verdict.

I completed this review for Sheng Yin at 2027-01-01T13:10 UTC as a delegated agent in a fresh isolated context with no role in developing the proof.
I checked the entire working version of [C1028 v11](../../claims/Yin_C_G1028_v11.md#statement) with file SHA-256 `388294F550FDDE7540C9E41CCEEC68E28DE13ADCAB54C90E51196099B1DF7CD1`.
I formed my initial findings from the candidate and the cited mathematical arguments with assessment histories withheld.
I then checked the applicable input decisions and the local source evidence.
I used no prior review verdict, proposer discussion or defense.

### Width and finite index

The unit constant term of $P$ makes $X$ invertible modulo $P$, and monic division gives $M^d$ elements after reduction modulo $M$.
The same nonvanishing of the roots permits shifting a Laurent relation to start at zero.
A minimal vanishing subsum with the original coefficients has at least two terms.
At a gap from $e_i$ to $e_{i+1}$, the suffix divided by $X^{e_{i+1}}$ takes a nonzero algebraic integer value at $\alpha$ by minimality.
On conjugates outside the circle the prefix bounds its modulus by $e^J|\gamma|^{e_i-e_{i+1}}$, and on the rest the suffix gives $e^J$.
Its absolute norm is at least one, so $(e_{i+1}-e_i)\mu\le dJ$.
Summing gives $w\le dW$, and $P\mid F$ gives $w\ge d$.

For (5), evaluation at the distinct roots diagonalizes multiplication by $A$ over the splitting field.
The nonzero determinant gives the index over the integers by unimodular row reduction and successive reduction from the last coordinate of the triangular matrix.
Reduction modulo $M$ maps this cokernel onto the required quotient.
Each conjugate contributes at most $\log\ell(A)+w\log\max(1,|\gamma|)$ to the logarithm of the absolute determinant.
Every nonempty proper subsum of $F$ therefore costs at most $dJ+w\mu\le dsJ$ for the whole modulus.

### The primitive rational relation and the derivative

The original dependence contains a minimal dependent set over $\mathbb Q$.
Division by its lowest power preserves every rational dependence and leaves distinct exponents between zero and $w$.
In power basis coordinates any $h-1$ of these $h$ columns are independent, so the kernel is a line whose primitive integer generator has no zero entry.
Evaluation of the power basis at the roots is invertible, so the same rank holds for the conjugate matrix over the splitting field.
The signed minors of any $h-1$ independent rows give a nonzero vector $\lambda(a_i)_i$.
Primitivity gives integers $z_i$ with $\sum_i z_i a_i=1$, so $\lambda$ is the same integral combination of the signed minors and is an algebraic integer.

For each automorphism $\sigma$ the largest absolute minor is $|\sigma(\lambda)|\max_i|a_i|$.
The average of $\log|\sigma(\lambda)|$ is nonnegative because the norm is a nonzero integer.
In the determinant upper bound each selected row contributes on average at most $w\mu/d$ to the logarithm, since its root has a uniform orbit.
This uses only the individual row distributions.
Allowing $(h-1)!$ summands and $\ell(G)\le h\max_i|a_i|$ gives $\log\ell(G)\le\log(h!)+(h-1)w\mu/d\le J_1$.

Among $B^{h-1}+1$ fractional part vectors for the multiples of $(b_i/M)_{i>0}$, two occupy the same half-open cube of side $1/B$.
Their positive index difference $a\le B^{h-1}$ gives signed residues of size at most $M/B$.
If all vanish, $M/\gcd(a,M)>W$ divides all $b_i$, giving a nonzero relation of degree below $d$ at that power of $\alpha$.
This contradicts the full power degree hypothesis.
Since $r_0=0$, the surviving coefficients $a_i r_i$ have nonempty proper support, so rational minimality gives $A(\alpha)\ne0$.
Writing $G=PH$ by integral monic division yields $A=aXHP'$ in $\mathcal R$.
Thus $(A)\subseteq(P')$ and the quotient by $A$ surjects onto the quotient by $P'$ even if $aH$ is a zero divisor.
Applying (5) with $\ell(A)\le (M/B)\ell(G)$ and $w\mu\le d(s-1)J$ proves (1).

### The period and its prime powers

Applying the same argument to $(e_i/T)_{i>0}$ gives $c=\gcd(a,T)\le B^{t-1}$ and $T=cL$.
If $L\le W$, monic division by $X^T-1$ gives $|D|\le M^T$ and the first bound in the maximum, including $T=1$.
If $L>W$, the degree test at $\alpha^L$ makes the sum over $L\mid e_i$ proper and it contains the constant term.
Because $a'=a/c$ is invertible modulo $L$, the representatives $k_i$ vanish exactly on this subsum and $e_i-uk_i$ is divisible by $L$.
The equality $a'e_i/L=ae_i/T$ gives $|k_i|\le L/B$, with a consistent choice at a tie for $B=2$.
The formula for $X$ in $Y,Z$ permits negative exponents and proves cyclic generation even when $u$ shares a factor with $T$.
Equation (8) follows term by term and $f_0=A$ is the same subsum at every prime.

The factors $g_j$ telescope to $Z^c-1$.
Multiplication by $G_j$ followed by projection maps $D_\ell$ onto $D_j$ and commutes with $A$.
The quotient is killed by $g_j$ and (8), and the map stays onto after taking quotients by $A$.
This gives the inequality in (9), while $\sum_j\deg g_j=c$ gives the size identity by monic division.
The filtration requires no coprimality among the $g_j$.

In $S_j$ the relation $Z^{c_0\ell^j}=1$ holds, and Bézout's identity recovers $Z$ from $U,V$.
The two presentations have equal free rank $c_0\deg\Phi_{\ell^j}$ over $O$, including $j=0$.
The reduction of $U^{c_0}-1$ is squarefree since $\ell\nmid c_0$.
At each lift the error has degree below $c_0$, and reduction modulo each factor proves injectivity of the correction map between spaces of that dimension.
Comaximality lifts because an element congruent to one modulo $\ell$ is a unit.
On each resulting component the residue modulo $\ell$ of the coefficient ring in $U$ is a field.
For $j>0$, set $m=\ell^{j-1}(\ell-1)$.
The geometric sum reduces to $\pi^m$ modulo $\ell$ and has constant term $\ell$ before reduction.
Thus $\pi^{mb}=0$, the factor $H(\pi)$ with constant term one is a unit, and $\ell\in(\pi)$.
Reduction modulo $\pi$ gives the same residue field.
For $j=0$ one takes $\pi=\ell$ directly.
In either case a nonzero element lies in a highest power of $(\pi)$ and the remaining factor is a unit, including the field case.

### Image and quotient sizes

If every coefficient vanishes in a local component, $AD'=0$ there.
Otherwise take $l$ to be the minimum of the $\pi$-adic orders of the nonzero coefficients, write $f_k=\pi^l r_k$ and take $r_k=0$ for zero coefficients.
On $N'=\pi^lD'$ the polynomial with coefficients $r_k$ annihilates $\pi^l x$ by (8) applied to $x$.
This step involves no cancellation of $\pi^l$.
At least one $r_k$ is a unit and survives modulo $\pi$.
Shifting the least surviving exponent to zero gives a polynomial with nonzero constant term and degree at most $2L/B$.
The residue field Laurent quotient has dimension at most that degree, with dimension zero for a single monomial.
Cyclicity gives the same bound for $N'/\pi N'$.
The quotient by the span of lifted generators equals its own multiple by $\pi$ and vanishes by nilpotence.
Since $A=f_0$, the inclusion $AD'\subseteq N'$ gives $\log|AD'|\le (2L/B)\log|S'|$.

Products of component orders and successive quotient orders give the full order even for zero modules, whose order is one.
The image contributions sum to at most $(2L/B)c\log(\ell^b)$ at $\ell$.
The other contributions are at most $(1+v_\ell(c))\log|D_\ell/AD_\ell|$ by (9).
The weights are bounded by $1+(s-1)\log B/\log 2$.
The unweighted logarithms sum by Chinese remaindering to $\log|D/AD|\le L_M(A)$.
This applies (6) once across all primes and gives (2) since $cL=T$.

### Cyclotomic multiplicities and the residual congruence

At a root $\zeta$ of $C$, the relation from $V$ has nonzero rational coefficients even when some powers of $\zeta$ coincide.
Removing zero subsums away from the first term leaves a minimal relation, since the complement of any proper zero subsum containing that term could also be removed.
Its length is at least two.
Normalize the first root power to one and let $n$ be the order of the group generated by the normalized powers.
For $n=1$ all ratios are one.
For $p^a\parallel n$, the class of a primitive $p^a$-th root generates the quotient by the subgroup of order $n/p$.
The identity class contains the first term and omits at least one other term by the definition of $n$.
Grouping by these classes gives a polynomial of degree at most $p-1$ vanishing at the primitive root, with nonzero constant term by minimality.
Adjoining a primitive $p^a$-th root to the field of $(n/p)$-th roots generates the field of $n$-th roots.
The degree ratio $\varphi(n)/\varphi(n/p)$ is $p$ for $a>1$, which is impossible, and $p-1$ for $a=1$.
In the latter case the polynomial is a nonzero multiple of $\Phi_p$, so all $p$ classes occur, including when $p=2$.
Thus $n\mid Q_s$ and $\zeta^{T_i}=1$ for some $i>0$.

Multiplicity at least $r$ in $V$ would annihilate the first $r$ Euler derivatives starting at order zero.
Their matrix is Vandermonde on the distinct integers $n_i$ with nonzero column factors $\zeta^{n_i}$, also for negative exponents.
Each multiplicity in $C$ is therefore at most $r-1$.
Each covering binomial has simple nonzero roots in characteristic zero, so raising the factors to $s$ and using monic division up to sign gives the asserted integral divisibility.
For $r=1$ a monomial has no nonzero root, $C=\pm1$ and the product is empty.
A constant $C$ is also harmless for larger support.

Reducing (4) modulo $(M,P)$ gives $-XCP'=0$, hence $CP'=0$ since $X$ is a unit.
The equality holds modulo the full integer $M$, including every prime power dividing it.
Indeed vanishing there puts $C(dP-XP')$ in the ideal generated by $P$ modulo $M$, so a quotient can also be lifted coefficientwise if existence of $E$ is at issue.
Multiplication by $D_1$ maps $\mathcal R/D_2\mathcal R$ onto $D_1\mathcal R/D_1D_2\mathcal R$.
Taking logarithms of orders along the ideal chain gives subadditivity, and divisibility gives the upper bound on $L_M(C)$ in (10).
The lower side uses $L_M(CP')=L_M(0)=d\log M$.

### Uniformity of the exclusion

Write $x=\log d$ and $y=\log M\ge x^\delta$ for fixed $0<\delta\le1$.
The subpower bounds give $1+W,J_1,sJ,\log Q_s\le x^{o(1)}$ using $\log(s!)\le s\log s$.
With $B_1=\lfloor\exp(y/(2s))\rfloor$ we have eventually $B_1\ge2$ and $WB_1^{s-1}/M\le W\exp(-y/2)=o(1)$.
Since $\log B_1\ge y/(2s)-\log 2$ and $\log 2+J_1+(s-1)J=o(y/s)$, the saving in (1) is at least $dy/(3s)$ as in (11).

For $B_2=\lceil\exp(x^{\delta/2})\rceil$ the first entry of (2) divided by $dy$ is at most $\exp(-x+x^{\delta/2+o(1)})$.
The period term is at most $2\exp(x^{o(1)}-x^{\delta/2})$ after the same division, since $T_i\le Q_s N$ and $\log(2+N/d)\le x^{o(1)}$.
The remaining term is at most $x^{-\delta/2+o(1)}$.
All three tend to zero even with the factor $s^3$.
With at most $s-1$ indices this gives $s\sum_i L_M(X^{T_i}-1)=o(dy/s)$, contradicting (10) and (11) also for the empty sum.
The tail may depend on the assumed growth rates and $\delta$.
These estimates use no upper bound on $M$ and are independent of $E$ and the coefficient sizes of $V$.

### Sources and limits

I checked the cited project arguments at their actual uses and confirmed that the selected decisions include those passages.
The gap calculation precedes any prime reduction, and the cover uses the characteristic-zero relation before any removal of prime factors from a period.
The finite-field restrictions and the denominator construction in the earlier claims supply no hypotheses here.

I accept the stated normalization, the centered Jensen formula and the splitting-field facts within the cited local inspection evidence.
After removing zeros at zero, Jensen at radius one adds $\log(1/|z_i|)$ for each interior zero to the logarithm of the absolute constant term.
Boundary logarithms are integrable, and the leading coefficient remains in the total root formula.
Irreducibility over $\mathbb Q$ gives separability and a transitive orbit in the finite Galois splitting field as required for the minor average.
The local cube argument proves the approximation step, and the rational relation calculation agrees with the recorded Eve99 passage.
The cited evidence is adequate for these uses.
I did not inspect the original source proofs anew or rely on the original proof of Mann's theorem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1028 v11 context](../../claims/Yin_C_G1028_v11.md#origin) | I checked the scope of the comparison with the earlier count of distinct reduced roots. |
| [Finding](#finding) | [C1028 v11 finite bounds](../../claims/Yin_C_G1028_v11.md#statement) | I checked the normalization, the two quotient orders, the power degrees and the separate ranges of the parameters. |
| [Finding](#finding) | [C1028 v11 exclusion](../../claims/Yin_C_G1028_v11.md#sparse) | I checked the two sparse inputs, the span bound, all moduli in the stated range and the quantifier over Laurent polynomials. |
| [Finding](#finding) | [C1028 v11 width](../../claims/Yin_C_G1028_v11.md#width) | I checked the minimal subsum, the norm across each gap and the integer index estimate for the whole modulus. |
| [Finding](#finding) | [C1028 v11 derivative](../../claims/Yin_C_G1028_v11.md#derivative) | I checked rational minimality, the primitive height estimate, signed residues and the map of quotients giving (1). |
| [Finding](#finding) | [C1028 v11 period](../../claims/Yin_C_G1028_v11.md#period) | I checked both ranges of the reduced period, the common proper subsum and the Laurent relation (8). |
| [Finding](#finding) | [C1028 v11 filtration](../../claims/Yin_C_G1028_v11.md#layers) | I checked cyclicity, (9), the lifted factorization and the local rings for every prime power. |
| [Finding](#finding) | [C1028 v11 image](../../claims/Yin_C_G1028_v11.md#image) | I checked the divided relation on the image module, residue dimensions, lifting and the sum giving (2). |
| [Finding](#finding) | [C1028 v11 cover](../../claims/Yin_C_G1028_v11.md#cover) | I checked the order and multiplicity cover, the reduction of (4), the ideal inequalities and both asymptotic choices. |
| [Finding](#finding) | [C1028 v4 comparison](../../claims/Yin_C_G1028_v4.md#statement) | I checked the common hypotheses and the scope of the earlier prime and multiplicity restrictions. |
| [Finding](#finding) | [C1028 v4 gap argument](../../claims/Yin_C_G1028_v4.md#subsum) | I checked the nonzero shifted suffix and the characteristic-zero width bound before reduction. |
| [Finding](#finding) | [C1028 v5 cover](../../claims/Yin_C_G1028_v5.md#cover) | I checked the use of a block containing the first term and the separate exponent differences before stripping prime powers. |
| [Finding](#finding) | [C345 v204 rational relation](../../claims/Yin_C_G0345_v204.md#orders) | I checked the prime-power classes and the relative degrees giving divisibility of every ratio order, including repeated powers. |
| [Finding](#finding) | [Den09 normalization](../literature/Den09/Yin_U001.md#mahler-measure) | I checked natural logarithms and Haar probability in arXiv 0905.0604v1, Section 1, pages 1–2. |
| [Finding](#finding) | [Den09 root calculation](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local deduction retaining the leading coefficient, multiplicities and invariance under Laurent shifts. |
| [Finding](#finding) | [Hay59 centered formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the analytic hypotheses, signs and boundary treatment in the TIFR electronic edition, Part I, Section 1.2, pages 3–4, (1.2). |
| [Finding](#finding) | [JT26 norm convention](../literature/JT26/Yin_U001.md#polynomial-conventions) | I compared the monic convention from JT26, arXiv 2610.33631v1, Section 2, used in C1028 v4 with the determinant in (5). |
| [Finding](#finding) | [Mil22 splitting field](../literature/Mil22/readme.md#finite-splitting-field) | I checked the fixed field and root orbit used in averaging, from the 2022 edition, Chapter 3, pages 42–46. |
| [Finding](#finding) | [EPF26 attribution](../literature/EPF26/readme.md#dirichlet-simultaneous-selected-attribution) | I checked the simultaneous Dirichlet statement on PDF page 8 against the integer cube argument used twice. |
| [Finding](#finding) | [Eve99 in ND26 U005](../literature/ND26/Yin_U005.md#nd26-u005-mann) | I checked the homogeneous relation and attribution to Mann in the published edition, Section 2, pages 46–48, including coincident roots. |
