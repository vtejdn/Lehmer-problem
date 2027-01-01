---
author: Yin
---

# Independent review of the two radial jump crossings in C1032 v7

## Finding

I find the full argument for (1)–(7) sound under the stated hypotheses, including the specialization to sufficiently small strict records.
The example with freely chosen signed densities establishes the stated limitation for each fixed offset from the absolute crossing.
The lower bound for the kernel of the prescribed square root, the general Fourier error bound and the univalence question remain open in this argument.
This finding covers an intermediate Claim only and gives no Task verdict.

### Object and independence

I completed this review at 2027-01-01T17:58 UTC as a separate agent for Sheng Yin in a fresh context with no role in developing the proof.
I checked the entire working file [Yin_C_G1032_v7.md](../../claims/Yin_C_G1032_v7.md#statement) with SHA-256 `DC03031BF5DE7446B71C3716F72EAEC5994B54262B4584F59E4A19D7641D0FBF`.
This digest identifies the complete candidate file alone at the time of review.
I used the supplied scope and startup facts, the governing rules and the cited mathematical inputs.
I received no proof-development dialogue, defense or earlier verdict on this candidate.

For the first reading I cut the Claim texts at the assessment history heading and worked from the candidate and the relevant mathematical passages.
Some introductory text and an equation search exposed labels describing prior reviews of C855 v2 and C475 v1.
I based my initial findings on the formulas and arguments.
I then checked the relevant input decisions, review passages, source evidence and the part of the C231 proof that follows its assessment history.
The earlier findings in the bindings document the input interfaces.
I checked the deductions used here independently.

### Normalization and arithmetic

Den09, Section 1, gives the natural logarithm with Haar probability measure.
I checked the centered display (1.2) and the boundary argument in the Hay59 electronic edition, printed pages 3–4.
Removing a power of the variable preserves the integrand almost everywhere and leaves a polynomial with nonzero center value.
The boundary mean equals the logarithm of its absolute center value plus the sum of \(\log(1/|z_i|)\) over interior roots.
This cancels exactly the negative logarithms in the center value and preserves \(\log|c_0|\).
At a circle zero of order \(k\) the local singularity is \(k\log|\theta-\theta_0|+O(1)\), which is integrable and gives zero radial correction.
For monic \(P\) the positive logarithms sum to \(\mu\), so their maximum is \(B>0\) and \(B^2\le E\le B\mu\).

For C933 v35, (9), the constant two provides the ceiling \(\log 2\).
For measures at most this large, the coefficient of order \(j-i\) in degree \(j\) is bounded by \(2\binom ji\).
Thus the minimum exists at each degree bound.
A strict decrease excludes a zero root and a factorization into positive degrees, since at least one factor would have positive measure at most the minimum.
The bound \(e^\mu<2\) forces the nonzero constant coefficient to have modulus one.
I checked Smyth’s theorem on printed page 169 against Smy71 U001 and accept it at the stated theorem scope.
The root is an algebraic integer distinct from zero and one, and eventually \(e^\mu<\theta_0\) for the real root \(\theta_0>1\) of \(x^3-x-1=0\).
The conclusion \(P(X)=X^d P(1/X)\) gives constant coefficient one.
The endpoint qualification in the source audit concerns an auxiliary coefficient lemma and leaves this use intact.

For \(K=\mathbb Q(\alpha)\) and \(L=\mathbb Q(\alpha^h)\), each embedding of \(L\) has \([K:L]\) extensions with a common modulus on \(\alpha\).
The positive part of the logarithm of the product modulus equals the sum of the positive parts for the individual images.
For \(\gamma=N_{K/L}\alpha\), each embedding of \(\mathbb Q(\gamma)\) occurs \(f=[L:\mathbb Q(\gamma)]\) times, giving \(m(\gamma)=\mu/f>0\).
A proper subfield would therefore give an integral competitor of smaller degree even when \(f=1\).
This verifies the exact use of C231 and C933 for every root and every positive exponent.

The degree condition makes each list of powers a full set of distinct conjugates.
There are no roots of unity by irreducibility and positive measure, so inversion pairs the roots without fixed points.
The two reciprocal linear factors in each pair give the same monic quadratic in either convention for \(P_\ell\).
The two irreducibles have measures \(2\mu\) and \(4\mu\), hence are coprime, and their product has simple zeros and at least one interior zero.

The unrotated input in C855 v2 has exactly these hypotheses.
I checked Dim19 v1, Lemma 2.1 and Proposition 2.2, including the symmetric product argument on printed pages 3–4.
For each subset size the products of roots are the roots of a monic integer polynomial by symmetry.
For this list the difference of the fourth and second power sums modulo four is \(e_1^4-e_1^2+2(e_2^2+e_2)\equiv0\), where \(e_i\) are its elementary symmetric functions.
This proves the coefficient congruence in C860 v2, including its sign for every subset size.
Thus \(P_4=P_2+4W\) with \(W(0)=0\), and \(P_2P_4\) is a square modulo four.
In \(P_2(1+4W/P_2)^{1/2}\) the substituted \(W/P_2\) is integral of positive order and \(4^h\binom{1/2}{h}\) is twice the signed difference of the adjacent binomial coefficients in C855 for \(h\ge1\).
Each coefficient consequently uses a finite integral sum, and the value one selects the analytic germ in the candidate.

### Branch, signs and crossings

The product of principal roots is analytic on the radially connected slit domain and bounded by the square root of the maximum of \(|F|\) on the closed disk.
Outside the finitely many slit directions, each factor has a radial limit, including zero at any circle zero of that factor.
Conjugation gives real \(b_j\), and orthogonal projection bounds their squared sum and hence \(\Delta^2\).
On the plus side a passed factor approaches the negative axis from below in its argument \(1-z/\beta\), giving the negative imaginary square root.
The minus side gives the positive imaginary root.
The parity of all passed factors therefore controls the jump, including cancellation between successive zeros on the same ray.
At a zero both limits vanish.
The variation density is \(|F(r\xi)|^{1/2}/(\pi r)\) on odd intervals and zero elsewhere.
It is bounded for each input because \(r\ge e^{-4B}\), and the first open interval has positive mass.

For the shortened sectors the differential is \(G(dr/r+i\,d\theta)\) with \(\partial_\theta G=ir\partial_rG\).
The outer arc runs counterclockwise and the inner arc clockwise.
The smaller angular side runs outward on the plus bank, so moving both radial sides to the other side of the identity gives \(H_{\xi,-}-H_{\xi,+}\) in (1).
This also holds for a single sector of limiting angle \(2\pi\).
The two banks cancel below the cut and the inner coefficient is zero for negative indices.
For fixed \(j\) the positive inner radius bounds every radial weight, permitting first the angular limits and then \(R\uparrow1\) by dominated convergence.
The omitted directions have arclength zero.

There is no mass at radius one, so \(M_j\to0\) at the negative end.
Positive mass on a compact interior interval gives divergence at the positive end.
A terminating Taylor series would square to a polynomial with only even zero multiplicities.
Thus infinitely many \(u_j\) have modulus at least one while \(b_j\to0\), ensuring a signed crossing.
Domination by \(M_j\) gives \(n\ge j_0\) even if either index is negative.
The step ratio is at most \(e^{4B}\), and the strict inequality at \(j_0-1\) gives the strict upper bound in (2).
Merging directions by the maximum only reduces the depth sums, initially \(6\mu\) and \(20E\) for the first and second powers.
Using \(\tanh x\le x\) and its integral gives \(0<S\le3\mu\) and \(0<\Gamma\le5E\).

### Multipliers and the delay

Translation by \(u_j\) preserves the distance to the integers.
For \(j<n\) zero is nearest, and \(\Delta\le\delta<1/2\) rules out a tie at \(n\), forcing a unique \(c\ne0\).
The resulting error vector in (8) has norm at most \(\delta\).
For \(0<v<1\) the coefficients of \(q(vz)\) have squared sum at most one by circle orthogonality and the series converges uniformly up to the unit circle.
Pairing the coefficients with \(I_n-c,I_{n-1},\ldots\) costs at most \(\delta\) by Cauchy–Schwarz.
The integrable majorant \(|z|^{-n}\) against \(|\sigma|\) justifies passage to \(v\uparrow1\) in (9).

Every summand in the exponent before multiplication by \(-\lambda\) has positive real part, and the term on its own ray is \(\tanh(T_\xi/2)\coth(t/2)\ge1\).
Thus the attenuation is at most \(e^{-\lambda}\) on every slit and the value at zero is \(e^{-\lambda S}\).
With \(\lambda=S^{-1}\log(|c|/(2\delta))>0\), (10) gives \(M_n\ge\delta e^\lambda\).
Dividing by \(|c|\) gives the first bound of (4), valid also for \(S\ge1\).

The interval from (SC1) is \([-2,2\cosh T]\) in the variable \(Z+Z^{-1}\).
The affine change in the candidate sends its endpoints to \(-1,1\) since \(2A=1+\cosh T\).
I read both generating functions in the retained Nat26 HTML, release 1.2.8.
Their numerators \(1-yw\) and \(1\) over \(1-2yw+w^2\) give the two initial pairs and the same recurrence.
For \(D\ge1\) the leading coefficients of \(\mathcal T_D\) and \(\mathcal U_{D-1}\) both equal \(2^{D-1}\), including \(D=1\).
The exponential sum for \(\mathcal U_{D-1}(\cos\theta)\) telescopes after multiplication by \(2i\sin\theta\).
It has endpoint values \(D\) and \((-1)^{D-1}D\), so (11) also holds when the sine vanishes.

The two contributions at \(Z^{-D}\) have the same positive sign and each is \(2^{D-1}(2A)^{-D}\).
Multiplication by \(Z^D\) removes all negative powers and leaves \(A^{-D}\) at zero.
On the circle the cross term vanishes and \(1-y^2-(1-x^2)/A^2=2(A-1)(1+x)/A^2\ge0\).
Equation (11) bounds the modulus by one and the circle mean of the squared modulus excludes a larger interior maximum.
On the slit \(1\le\cosh t\le2A-1\) and \(\sinh t/A\le2\tanh(t/2)\le t\).
These give (12) up to \(t=T\) and in the limit \(t\downarrow0\).
For \(D=0\) the constant polynomial gives every required bound.

The product at zero is \(e^{-D\Gamma-\lambda S}\) because \(\log A=2\log\cosh(T/2)\).
Using just the polynomial for the occupied ray gives \(e^{(n-D)t}(1+Dt)\le e^{j_0t}(1+4BD)\) before attenuation.
The choice \(\lambda=4B+\log(1+4BD)+\log(1/(2\delta))\) in (13) bounds its right side by \(2\delta\).
Taking logarithms subtracts \(S\lambda\) from \(\log|c|+\log(1/(2\delta))\), giving the second bound of (4).

### Constants and kernel

With \(L=\log(1/B)\) one has \(L\to\infty\) and eventually \(\delta=5\sqrt B<1/2\).
Using \(|I_n|\le(1+\delta)|c|\), \(|c|\ge1\) and \(S\le3\mu<1\), the logarithmic lower bound is
\[
  \left(\frac1{3\mu}-1\right)(L/2-\log 10)-\log(2(1+\delta)).
\]
Its ratio to \(L/(6\mu)\) tends to one.
When \(DE\le L\), the estimate \(E\ge B^2\) gives \(\log(1+4BD)\le L+\log(B+4L)=O(L)\).
Multiplication by \(S\) makes that cost \(o(L)\), so \(5DE\ge D\Gamma\ge L/2-o(L)\).
The complementary case \(DE>L\) already exceeds the required lower bound.
This proves both constants uniformly without restricting the number of rays or the relative rates of \(B\) and \(\mu\).
Since \(1/10>1/11\), any sequence violating \(D>L/(11E)\) at arbitrarily small measure contradicts (5).
Thus the floor in (7) gives \(J<n\) even at an integral quotient.
In the single exterior root case conjugation forces reality and the even powers put both interior zeros on the positive ray.
The jump density between them is real, continuous and nonzero, giving constant sign and \(D=0\).

For each fixed integer \(J\) the two radial weights are bounded.
The sum of absolute geometric terms is bounded by \(2/((1-r)+(1-s))\), integrable by splitting at \(r=s\).
The finite ray count and bounded variation densities justify termwise integration against the complex measures even for two points on one ray.
Conjugating the second integral gives exactly \(|I_{J-k}|^2\) for \(k\ge0\).
Every index in this sum precedes \(n\) for the \(J\) in (7), so the sum is at most \(\Delta^2\le25B\).

### Scope of the obstruction

For a positive real zero \(r_i\) the C475 normalization gives \(r_i(1-z/r_i)/(1-r_i z)\).
The example uses this formula only.
The poles are simple and \(V(\infty)=1/v\), so the partial fractions have real weights and no polynomial part.
The constant coefficient gives total mass one.
Unimodularity and uniform convergence on the circle give positive-index coefficient energy \(1-v^2\) for \(V\), hence \(v^2/(1-v^2)\) for the weighted moments.
This tends to zero since \(v\le b^m\).
For fixed \(m\) the difference after smoothing is dominated at index \(k\) by \(2b^k\sum_i|w_i|\).
This sequence is square summable, allowing the error \(1/m\) before \(m\) increases.

The negative-index norm tends to zero while \(I_0=1\), so \(n=0\) eventually.
For each fixed \(h\) the binomial expansion gives \(\liminf_m M_0\ge(1-a)^{-h}\).
Letting \(h\) increase forces \(M_0\to\infty\), and \(M_{-h}\ge a^h M_0\) then forces \(j_0\to-\infty\).
For fixed \(p\ge0\), eventually \(j_0+p<0\), so the kernel there tends to zero with the entire negative tail.
This conclusion uses free signs and sizes on a fixed interior interval and supplies no arithmetic example or uniform estimate for a growing offset.

### Source coverage

I found the source identifications and applicability sufficient for the passages listed below.
I verified the retained formulas and the local adaptations, including the integer coefficient argument and the strict threshold in the stated editions.
I did not re-audit the complete original proofs of Jensen’s formula or Smyth’s theorem.
The comparison with C855 uses the slit interval and the integral germ without requiring its capacity or determinant bounds.
The comparison with C475 imports no spectral or arithmetic assertion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1032 v7 context](../../claims/Yin_C_G1032_v7.md#origin) | The stated motivation concerns a single branch and the threshold 25B. |
| [Finding](#finding) | [C1032 v7 statement](../../claims/Yin_C_G1032_v7.md#statement) | I checked the entire statement, the class of inputs, (1)–(7) and the eventual specialization to strict records. |
| [Finding](#finding) | [Branch and jumps](../../claims/Yin_C_G1032_v7.md#jumps) | I checked squarefreeness, integrality, angular limits, parity, orientation and the radial limit for every integer index. |
| [Finding](#finding) | [Crossings](../../claims/Yin_C_G1032_v7.md#crossings) | I checked both minima, the merged depths, the nearest integers and the infinite sequence of errors in (8)–(9). |
| [Finding](#finding) | [Attenuation](../../claims/Yin_C_G1032_v7.md#mass) | I checked the real part on every ray and the choice of parameter in (10). |
| [Finding](#finding) | [Slit polynomials](../../claims/Yin_C_G1032_v7.md#polynomials) | I checked the recurrence, both endpoints, the constant term, both modulus bounds and degree zero in (11)–(12). |
| [Finding](#finding) | [Delay](../../claims/Yin_C_G1032_v7.md#delay) | I checked the product at zero and on the slits, the shift by D and the logarithms in (13). |
| [Finding](#finding) | [Small measure](../../claims/Yin_C_G1032_v7.md#small) | I checked both uniform constants, the strict delay and the example with one exterior root. |
| [Finding](#finding) | [Kernel](../../claims/Yin_C_G1032_v7.md#kernel) | I checked absolute convergence, conjugation, the index range and the floor in (7). |
| [Finding](#finding) | [Obstruction](../../claims/Yin_C_G1032_v7.md#limits) | I checked the rational function, smoothing, divergence of variation and the quantifiers for the signed densities. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked (9), all integer competitors, reciprocity and the degree of every positive power. |
| [Finding](#finding) | [C855 v2 hypotheses](../../claims/Yin_C_G0855_v2.md#statement) | Parts C and D specify the original conjugates and the unrotated germ. |
| [Finding](#finding) | [C855 v2 calculation](../../claims/Yin_C_G0855_v2.md#argument) | I checked the interval in (SC1) and the integral expansion immediately before (SC9). |
| [Finding](#finding) | [C475 v1](../../claims/Yin_C_G0475_v1.md#statement) | Only the normalization of a positive real Blaschke factor enters the example. |
| [Finding](#finding) | [Den09 normalization](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the natural logarithm and Haar probability convention. |
| [Finding](#finding) | [Den09 root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction from Jensen’s formula with the leading coefficient and all multiplicities. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered identity, its sign and the treatment of zeros on the circle. |
| [Finding](#finding) | [Nat26 first kind](../../literature/pdf/Nat26/section-18-12-20261103.html#E8) | I checked the numerator and denominator in DLMF 1.2.8, (18.12.8). |
| [Finding](#finding) | [Nat26 second kind](../../literature/pdf/Nat26/section-18-12-20261103.html#E10) | I checked the series starting at degree zero in DLMF 1.2.8, (18.12.10). |
| [Finding](#finding) | [Smy71 theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the monic irreducible input, the strict multiplicative threshold and positive reciprocity. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the edition and scope of the recorded inspection of printed pages 169–175. |
| [Finding](#finding) | [Smy71 limits](../literature/Smy71/Yin_U001.md#smy71-assessment-and-use) | I checked the unit reduction and the scope of the coefficient lemma endpoint qualification. |
| [Finding](#finding) | [C231 v1 statement](../../claims/Yin_C_G0231_v1.md#statement) | Part D gives the norm of a unit under a degree drop. |
| [Finding](#finding) | [C231 v1 argument](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | I checked the embedding count and the degree and measure in (17)–(19). |
| [Finding](#finding) | [C860 v2 statement](../../claims/Yin_C_G0860_v2.md#statement) | I checked the original powered polynomials and the lower bound of two on the coefficient depth. |
| [Finding](#finding) | [C860 v2 source](../../claims/Yin_C_G0860_v2.md#exact-dependencies-and-source-scope) | I checked the applicability of Dim19, Lemma 2.1, to the congruence used in C855. |
| [Finding](#finding) | [C860 v2 argument](../../claims/Yin_C_G0860_v2.md#argument) | I checked the divisibility of the series \(P_4/P_2-1\) by \(4X\). |
| [Finding](#finding) | [R1890 v1](Yin_R_G1890_v1.md#finding) | I compared the independent coverage of C933 v35 for strict records and degree descent. |
| [Finding](#finding) | [R515 v1](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | I compared the self-review of the norm product in C231 v1. |
| [Finding](#finding) | [R1086 v1](Yin_R_G1086_v1.md#raw-p2-whole) | I compared the independent coverage of the slit interval, the germ and its Dim19 input in C855 v2. |
| [Finding](#finding) | [R1076 v2](Yin_R_G1076_v2.md#mask-depth-whole) | I compared the independent congruence check for C860 v2 and its source passage. |
| [Finding](#finding) | [Den09 original](../../literature/pdf/Den09.pdf#page=1) | I checked the definition in Section 1 of arXiv 0905.0604v1. |
| [Finding](#finding) | [Hay59 original](../../literature/pdf/Hay59--tifr17.pdf#page=8) | I checked Part I, Section 1.2, printed pages 3–4, including the display (1.2). |
| [Finding](#finding) | [Smy71 original](../../literature/pdf/Smy71.pdf#page=1) | I checked the theorem display on printed page 169 in the published 1971 edition. |
| [Finding](#finding) | [Dim19 original](../../literature/pdf/Dim19.pdf#page=3) | I checked Lemma 2.1 and its coefficient argument on printed pages 3–4 of arXiv 1912.12545v1. |
| [Finding](#finding) | [Dim19 integrality](../../literature/pdf/Dim19.pdf#page=4) | I checked the square modulo four hypothesis and the normalized root in Proposition 2.2. |
