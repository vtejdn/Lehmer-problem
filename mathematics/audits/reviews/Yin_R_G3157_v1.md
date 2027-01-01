---
author: Yin
---

# Independent review of the denominators of power trace corrections

## Finding

At 2027-01-01T03:53 UTC I found no gap in the statement or argument of [C1021 v6](../../claims/Yin_C_G1021_v6.md#statement), including the exact degree-ten example.
Along a single dyadic subsequence the error tends uniformly to zero while the minimum normalized logarithmic denominator norm tends to infinity and \(\log(3/2)\le m(P_n)\le\log 8\).
The estimates leave the simultaneous choice on shrinking strict records open.
This finding concerns the intermediate Claim alone and makes no Task decision.

Sheng Yin is the human record author.
I acted as a separate Codex reviewer in a fresh context and had no role in developing the proof.
I checked the working file with SHA-256 `E1DC9586DEBC49454246CB2C5462FA17F6DB879F2C46533EE293AD9A04BC10C8`.
I first read the candidate and the mathematical inputs preceding their assessment histories and calculated the degree-ten data independently.
I formed my initial findings before consulting the selected input decisions, the source inspections and the cited passages in the originals.
I then checked the two cited sections of C399 v1 that follow its history, compared the calculation with J225 and ran its verifier.
I used no proposer discussion, defenses or prior review verdicts to establish the proof.

### Normalization and trace representatives

The Haar integral uses natural logarithms.
After removing powers of the variable, centered Jensen at radius one adds the interior zero corrections to the logarithm of the absolute constant term.
This gives the total root sum including the leading coefficient, with multiplicities and integrable boundary zeros.
In particular the height of the unit \(z\) is \(\mu/d\).
For a strict record below \(\log 2\), a zero root could be removed and a proper factorization would yield a lower-degree positive measure at most the record value.
The leading and constant coefficients have absolute value one by the root formula.
For sufficiently small positive measure the irreducible monic polynomial therefore meets Smyth's strict multiplicative threshold and satisfies \(P(X)=X^d P(1/X)\).
Irreducibility and positive measure exclude roots of unity, and the constant term excludes zero.

Multiplication by \(P\) sends the trace expansion to the polynomial with values \(P'(u)\sigma W\) at \(u=\sigma z\).
The missing negative powers in the truncation give an error of order \(X^{-d-1}\) after division by \(P\).
The distinct characteristic-zero roots therefore give exactly the prescribed first \(d\) traces and force uniqueness.
The integral linear truncation applied to the traces of \(D_k(z)\) gives the remainder of \(D_kP'\) since both polynomials have degree below \(d\) and agree on every root.
Coefficientwise parity proves (1) for every sign choice.
The congruence \(t_{2k}\equiv t_k\bmod 2\) also follows by squaring the root sum modulo two with multiplicities.
As the truncations of the individual basis vectors have successive degrees \(d-1,\ldots,0\) and leading coefficients one, the trace dual of \(\mathbb Z[z]\) is \(P'(z)^{-1}\mathbb Z[z]\).

### Denominators and simultaneous minima

In the full ring of integers the ideal quotient has order \((v(P')-v(A_e))_+\) at every prime, evaluating at \(z\) and allowing \(v(0)=+\infty\).
This also handles primes over two and \(A_e(z)=0\).
The product of the derivatives has absolute value \(\Delta\).
In the splitting field, dividing each linear resultant factor by a coefficient of minimal order gives nonzero reductions whose product stays nonzero.
Thus the coefficient ideal is the product of the extended conjugates of \(\mathfrak g=(P'(z),A_e(z))\), even if some reduced factors coincide.
The sum of \(ef\) over all primes above a prime of each conjugate field is \([L:K]\).
Taking norms gives \(c_e^{[L:\mathbb Q]}=(N\mathfrak g)^{d[L:K]}\), proving (2) independently of the index of the power order.

For \(H_q\) the leading modulus is \(\Delta^q r^{dq}\), and each of the \(d\) factors contributes \(q\log^+(|\sigma E|/r)\) to the root sum.
This counts coincident images and includes \(E=0\).
The circle bound and expansion of the linear factors put the log length between the measure and that measure plus \(d\log 2\).
Division by \(dq\) and subtraction of the specified logarithms give both forms of (3).
The error bound is common to the entire finite choice set, so evaluating at a true minimizer gives the upper estimate for each minimum and the pointwise lower estimate gives the other side.
At rational \(r\) all polynomial and length operations are rational.

If \(w_k>0\), some prescribed trace is nonzero, and \(E=D_k(z)-2y\) makes \(\mathfrak b_e(E)\) a nonzero integral ideal of norm at least one.
Multiplying the \(w_k\|P\|_1\max(1,|u|)^{d-1}\) bounds over the embeddings gives exactly (4).
For \(w_k=0\) the unit factor \(z^k\) drops out and the ideal \((2,z^k-1)\) contains the nonzero principal ideal \((z^k-1)\).
For \(x=z^k\), the auxiliary product \(\prod_{j=1}^{s-1}(x^j-1)^{s-j}\) contains \((x-1)^{s(s-1)/2}\) with integral remaining factor.
The maximum principle applied to the product polynomial and its reverse extends the circle estimate with the factor \(\max(1,|\sigma x|)^{s(s^2-1)/6}\).
The Vandermonde bound \(s^{s/2}\) on the circle and degree \(s(s^2-1)/6\) give the stated norm estimate by taking the product over all \(d\) embeddings and dividing the logarithm by \(ds(s-1)/2\).
In particular \(0\le\log 2-b_e\le (\log s)/(s-1)+(s+1)k\mu/(3d)\).
This retains every multiplicity when \(x\) generates a smaller field.
First choosing \(s\) large and then taking \(\mu\) small makes both terms uniformly small since \(h(x)=k\mu/d\le\mu\) even at \(k=d\).
Consequently \(b_e\) tends uniformly to \(\log 2\) in this case.
The separate prime minima in (7) give a lower bound for each common choice, so a vanishing total cost forces the stated necessary condition, including the empty-set convention.
Primewise minimizers may differ.

### The reciprocal family

For every \(n=2^m\) with \(m\ge2\), the reduction modulo three is separable and all roots have order \(4n\).
The \(2\)-adic valuation of \(3^{2^a}-1\) starts at three for \(a=1\) and increases by one at every squaring.
This gives orbit length \(n\), and reduction modulo eight excludes inversion within either orbit.
The arc test has endpoint values \(-2\) and \(1\).
The monic irreducible factor of the resulting unit-circle root contains its inverse by conjugation, hence equals its normalized reciprocal.
Gauss's lemma gives integral monic factors with unit constant terms.
Reduction preserves their degrees and inversion symmetry, so this factor must contain both orbits and exhaust \(P_n\).

Up to \(3^{-1/(n-1)}\) the product of the two decreasing factors falls from one to zero while \(8x^{2n}\) increases, so the positive crossing is unique there.
At the crossing both factors \(1-3s^{n\pm1}\) are strictly positive.
Equality in the two reverse triangle bounds forces the phase of a competing root to have order dividing both \(n-1\) and \(n+1\), which are coprime.
Thus the smallest root in modulus is unique and reciprocity gives a unique largest one.
A collision of any two distinct roots under any positive power would persist under an automorphism carrying the first to this largest root, which is impossible.
This gives degree \(2n\) for every positive power of every root.
The equation at \(\alpha>1\) yields \(\alpha^{n-1}<6\), giving the two-sided annular estimate.
The norm of \(z^{2n}+1\) is nonzero since its vanishing would force \(z^2=-1\), impossible by degree.
Its divisibility by \(3^{2n}\) and its upper bound \(2^{2n}\exp(2n\mu)\) give the lower measure bound, and length eight gives the upper one.

Modulo two the logarithmic derivative is a formal series at zero since the constant term is one.
The two odd exponents give the two divisibility indicators, with at most three and two hits per shifted window even for \(n=4\).
The root one occurs twice and cancels in characteristic two.
The other \(2n-2\) roots are distinct and nonzero.
The first \(2n-2\) equations for an empty support form an invertible Vandermonde system on precisely these nodes.
They force \(\lambda^{2k}-\lambda^k=0\) at each such node, hence \(\lambda^k=1\), which also holds at the omitted root.
Both separable binomials divide \(X^k-1\) individually even for even \(k\).
The remainders then force the two coprime integers \(n-1,n+1\) to divide \(k\), contradicting \(1\le k\le2n<n^2-1\).
This proves both support bounds without imposing a sign restriction.

Irrationality of \(\theta_0/\pi\) follows from the rational noninteger \(2\cos\theta_0=2/3\).
Whenever the distance from \(n\theta_0/\pi\) to the nearest integer is below \(1/4\), it is positive and doubles at the next dyadic step, so every tail has a distance at least \(1/4\).
Along these same indices, failure of a uniform lower derivative bound would give roots with \(|P_n'(u)|/\sqrt n\to0\).
Writing \(P_n(u)=u^n(u^n+u^{-n}-3(u+u^{-1}))\) gives the displayed derivative identity at a root.
The differentiated equation and the annulus give \(u^n-u^{-n}=o(n^{-1/2})\).
The quartic \(9(u^2+1)^2-4u^2\) then has value \(o(1/n)\).
Its four zeros are simple, so on a converging subsequence \(u-w=o(1/n)\) at one of them.
The power difference is bounded by \(6n|u-w|\), and the inverse power difference obeys the corresponding bound with \(|u^{-1}-w^{-1}|\).
Both tend to zero, contradicting \(|w^n-w^{-n}|\ge\sqrt2\).
Consequently \(|P_n'(u)|\gg\sqrt n\) simultaneously at all roots.
The bound \(|B_e(u)|\le 80\cdot6^3\) holds throughout the same windows for every choice of signs.
It follows that \(|\sigma E|\le C/\sqrt n\) with one constant, hence \(N\mathfrak b_e\ge(\sqrt n/C)^{2n}\) and \(a_e=0\) eventually for each fixed positive radius.
No shrinking-radius assertion is needed.

### Independent finite check

I expanded \(X^5 Q(X+X^{-1})\) for the quintic in C399 and checked its five rational sign brackets and the expanding root bounds \(117/100<\beta<118/100\) exactly.
Modulo two \(Q\) has neither linear factor and its remainder modulo \(X^2+X+1\) is \(X\).
A reducible quintic would have a factor of degree at most two.
Thus \(Q\) is irreducible, and the negative value of \(u^2-4\) at an interior real conjugate forces the quadratic extension and degree ten.

I used a separate in-memory Python calculation with integer and rational arithmetic.
Newton identities gave \(t_1,\ldots,t_{29}\), and I computed resultants by Euclidean division over the rationals.
For polynomials of degrees \(m,n\) with divisor leading coefficient \(b\) and nonzero remainder of degree \(l\), the recurrence multiplies the resultant of the divisor and remainder by \((-1)^{mn}b^{m-l}\).
A zero remainder with nonconstant divisor gives zero, and a constant divisor gives \(b^m\).
The ten support sizes were \(5,3,4,3,3,4,2,1,4,5\).
For all 142 pairs I checked integrality of \(A_e\) and recovered \(\operatorname{Res}_X(P,TP'-A_e)\) by forward differences at \(-5,\ldots,5\), with an extra evaluation at \(13\).
Every content was one.
I obtained \(\Delta=1332031009=36497^2\).
The product of the signed norms of the \(B_e(z)\) was congruent to \(807069879\) modulo \(\Delta\), with gcd one.
A prime dividing \(P'(z)\) and \(A_e(z)\) would also divide \(B_e(z)\), contradicting that gcd.
Both checks give \(N\mathfrak b_e=\Delta\) throughout.

For \(J_8=\{8\}\) and \(e_8=1\), I obtained \(B_e=X+1\) and independently recovered the descending coefficients of the negative resultant in the candidate.
They were
\[
(1332031009,0,-43759903,7262903,-929514,264973,-14046,1295,-113,8,-1).
\]
I also checked all eleven original evaluation points from zero through ten.
The weighted tail \(743646186\) is strictly less than the leading coefficient, ruling out every root of modulus at least \(1/3\), including the boundary.
This gives \(a_e=0\) at \(\rho=1/6\) for this witness.
The separate replay of J225 matched the supports, counts, residue and polynomial.
Its multiplication matrices use all required powers through \(38\) and its determinant recurrence counts each inversion at the addition of the later column.
The verifier I inspected and ran had SHA-256 `967B76DABEF4853C1AF96CE426E753005CCF95A5095DFABD8FED933DF7B2EEA8`.
These finite checks concern this polynomial alone.

### Source coverage

I found the cited evidence sufficient for the uses below.
I checked the selected Claim arguments and decisions and compared the local source records with the relevant original passages, including the boundary treatment in Hay59 and the strict inequality on the scanned page of Smy71.
I used Den09 for the integral, with the root formula derived by Jensen and the height normalization checked separately in BGH21.
I checked the ideal formulas in Sut21c, Lecture 6, pp. 4–5, and the degree sum in the 15 October 2026 snapshot of Stacks Tag 09E8.
I accept the external statements at these interfaces without claiming independent review of their full proofs.
The strategy and Task references below specify context only.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Motivation](../../claims/Yin_C_G1021_v6.md#origin) | I checked the divided trace congruence and the scope of the proposed test. |
| [Finding](#finding) | [Two costs](../../claims/Yin_C_G1021_v6.md#statement) | I checked the hypotheses, formulas (1) through (6), both minima and all quantifiers. |
| [Finding](#finding) | [Interpolation](../../claims/Yin_C_G1021_v6.md#trace) | I checked recovery, uniqueness, trace integrality and coefficientwise division by two. |
| [Finding](#finding) | [Ideal cancellation](../../claims/Yin_C_G1021_v6.md#ideals) | I checked the ideal quotient, resultant content, absolute norms and the separate local minima in (7). |
| [Finding](#finding) | [Coefficient lengths](../../claims/Yin_C_G1021_v6.md#length) | I checked both estimates, their errors after minimization and the rational calculation. |
| [Finding](#finding) | [Two support cases](../../claims/Yin_C_G1021_v6.md#bounds) | I checked the norm lower bound and the uniform limit for empty supports. |
| [Finding](#finding) | [Reciprocal family](../../claims/Yin_C_G1021_v6.md#family) | I checked irreducibility, every power degree, the annulus and both measure bounds. |
| [Finding](#finding) | [Shifted traces](../../claims/Yin_C_G1021_v6.md#parity) | I checked the repeated root, both window counts and the exclusion of empty supports. |
| [Finding](#finding) | [Derivative estimate](../../claims/Yin_C_G1021_v6.md#derivative) | I checked the dyadic selection, the quartic argument and uniformity for every exponent and sign vector. |
| [Finding](#finding) | [Degree ten](../../claims/Yin_C_G1021_v6.md#lehmer) | I checked every denominator and the specified witness for the radius bound. |
| [Finding](#finding) | [Necessary condition](../../claims/Yin_C_G1021_v6.md#limits) | I checked the quantifiers for a common choice on shrinking strict records. |
| [Finding](#finding) | [C147 v193 hypotheses](../../claims/Yin_C_G0147_v193.md#support) | I matched multiplication by the unit to its companion matrix with \(p=2\) and \(e=1\). |
| [Finding](#finding) | [C147 v193 series](../../claims/Yin_C_G0147_v193.md#generating) | I checked trace divisibility and the logarithmic derivative with repeated reduction. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked the strict record definition, lower-degree competitors and eventual reciprocity. |
| [Finding](#finding) | [C901 v400](../../claims/Yin_C_G0901_v400.md#coordinate) | I checked the top coefficient trace pairing for the power order. |
| [Finding](#finding) | [C147 v322](../../claims/Yin_C_G0147_v322.md#places) | I checked multiplicativity of the finite Gauss norm for factors with arbitrary content. |
| [Finding](#finding) | [C933 v4](../../claims/Yin_C_G0933_v4.md#weights) | I checked only the field extension and ideal norm formulas at the start of this section. |
| [Finding](#finding) | [C345 v730 bound](../../claims/Yin_C_G0345_v730.md#statement) | I checked the complete cyclic norm bound with powered-field multiplicities. |
| [Finding](#finding) | [C345 v730 proof](../../claims/Yin_C_G0345_v730.md#auxiliary) | I checked the Vandermonde estimate and the exponent of the first cyclotomic factor. |
| [Finding](#finding) | [C147 v179](../../claims/Yin_C_G0147_v179.md#family) | I checked the two-factor comparison and its adaptation to coefficients three and eight. |
| [Finding](#finding) | [C399 v1 algebra](../../claims/Yin_C_G0399_v1.md#lehmer-infinite-core-proof) | I checked the trace quintic, irreducibility and root locations. |
| [Finding](#finding) | [C399 v1 discriminant](../../claims/Yin_C_G0399_v1.md#lehmer-compact-complete-enumeration) | I compared the polynomial discriminant only. |
| [Finding](#finding) | [J225 input](../../computations/programs/Yin_J_G0225/readme.md#question-and-scope) | I checked the polynomial, trace window and sign convention. |
| [Finding](#finding) | [J225 method](../../computations/programs/Yin_J_G0225/readme.md#files) | I checked the power reduction, determinant implementation and trace indices. |
| [Finding](#finding) | [J225 certificate](../../computations/programs/Yin_J_G0225/readme.md#control) | I reproduced the finite output independently and compared it with the verifier replay. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the natural logarithm and Haar probability convention in v1, pp. 1–2. |
| [Finding](#finding) | [Den09 U001 deduction](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the leading coefficient and treatment of zero and boundary roots. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula (1.2) and the boundary argument on printed pp. 3–4. |
| [Finding](#finding) | [JT26 U001](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked Section 2 for length and the monic resultant convention used in the audit. |
| [Finding](#finding) | [BGH21 U001](../literature/BGH21/Yin_U001.md#normalization) | I checked integer prime orders, absolute norms and height in v5, Section 2. |
| [Finding](#finding) | [The26b U001](../literature/The26b/Yin_U001.md#the26b-u001) | I checked Tag 09E8 for all primes in a finite separable extension over a discrete valuation ring. |
| [Finding](#finding) | [Hun74 U006](../literature/Hun74/Yin_U006.md#hun74-u006) | I checked the arithmetic Frobenius action in Chapter V, Section 5, over the prime field of order three. |
| [Finding](#finding) | [Hun74 Gauss lemma](../literature/Hun74/readme.md#primitive-products) | I checked Lemma III.6.11 and its application to rational monic factors over the integers. |
| [Finding](#finding) | [Mil22 splitting fields](../literature/Mil22/readme.md#finite-splitting-field) | I checked the conjugate orbit statement of Remark 3.14 on book page 46. |
| [Finding](#finding) | [Smy71 U001](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the edition and inspection scope supporting the strict record implication. |
| [Finding](#finding) | [Smy71 threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict product hypothesis and the reciprocal conclusion on printed page 169. |
| [Finding](#finding) | [S87 question](../../strategies/Yin_S_G0087.md#mechanism) | I compared the requested simultaneous costs with the restricted interpolation test. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I identified the cited continuation solely as the context of this Claim. |
| [Finding](#finding) | [Common objective](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the unrestricted measure convention and objective with the limited scope of the examples. |
