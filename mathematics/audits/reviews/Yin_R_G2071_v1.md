---
author: Yin
---

# Independent review of interpolation and the price of excluding one factor in C147 v250

## Finding

At 2026-12-20T20:01 UTC I found the theorem in [C147 v250](../../claims/Yin_C_G0147_v250.md#statement), including [the multiplicities in (7)](../../claims/Yin_C_G0147_v250.md#multiplicities), supported by the proof.
I found no mathematical gap in (1)–(26) or unresolved source dependency for these assertions.
The boundedness in the opening description has the precise one-sided meaning of (4), as detailed below.

I reviewed for Sheng Yin in a separate isolated Codex context and took no part in developing or repairing the argument.
I checked the entire 557-line working file before any later decision, with SHA-256 `B64E0B0730629BD27D6142CF2885177B85FD70B01AFABCEE7A9307BFDB9B852C`.
I first read the Task requirements, the candidate and the necessary mathematical passages of its predecessors without proposer dialogue, defenses or prior verdicts.
After forming my findings I checked the relevant source records, retained passages, decisions, review relationships and exact bindings.

### The polynomial family and the powers of its roots

Reversing the five terms of \(A\) gives the displayed \(A^*\), with difference \(2(1-Y)^2(1-Y^{2K})\) and sum \(2Y^2+2Y^{2K}\).
Both differences used in the divisions in (1) contain \(1-X^K\) and still vanish at one after division.
The numerators reverse to their negatives at degree \(d+K\), and their constant and leading coefficients are \(1,-1\), respectively.
This gives integral monic reciprocal quotients of degree \(d\) with constant term one.
The values at one are \(2,4\), and at \(-1\) the numerator of \(P_0\) is \(4\) and its denominator is \(2\).
Cancellation modulo two gives (9) since \(d=2^{3u+1}\).
The translate of \(P_0\) is monic Eisenstein, and multiplication at opposite arguments gives \(F(X^2)\) because \(n\) is even and \(K\) odd.

In a common splitting field with \(v_2(2)=1\), every root reduces to one.
Dividing the shifted equation by two leaves \(\gamma^d/2\) equal to \(-1\) in the residue field, since the intervening terms contain positive powers of \(\gamma\).
Thus the depth is \(1/d\), and \((\gamma/\gamma')^d\) reduces to one.
The only residue with this power is one, giving the strict inequality in (10) after subtracting and dividing by the unit \(\alpha'\).
The odd part of any torsion ratio must be trivial by the geometric sum.
For order \(2^b\) the translated equation gives depth \(2^{1-b}\), also for \(b=1\), so \(b-1\le3u\).

A first dyadic collision would give opposite roots in the preceding list of \(d\) distinct conjugates.
The minimal polynomial then has degree \(d\) and equals its reflection, by irreducibility and the even degree.
In (11) each squaring step before \(v\) uses the even inner exponent and the odd outer exponent \(K\).
Evenness before \(v\) would force equality of powers of two nonproportional polynomials.
At and after \(v\), the logarithmic coefficient at \(2^t l\) measures the inverse power sum of the level \(v+t\) roots with multiplicities, which must vanish for odd \(l\) under evenness.
Through degree three the ratio raised to the even power \(n\) is \(1-2nX^2-4nX^3\), and both \(2K\) and \(2K+1\) exceed \(K+3\).
This gives the positive corrections in (12).
The coefficient from \(\log B\) at \(2^t\) is nonzero for \(t=0\) and \(2\le t\le u\) by the cosine of \(2^t\pi/4\).
For \(t=1\), \(K+3\equiv2\bmod4\) kills that cosine and leaves \(4n\).
These indices cover the full range through \(3u\), so no two conjugates can agree at any positive power.
In particular the square has minimal polynomial \(F\) and the full root list doubles the total logarithmic measure.
For either sign the translate of \(P_0(\pm X^2)\) is monic, reduces to \(X^{2d}\) and has constant term \(2\), forcing degree \(2d\) for every second preimage.

### The measure limit

The three-variable polynomial is fixed, and substitution recovers the numerator of \(P_0\) with \(C'=Y^2Z\overline C\) on the torus.
For a bounded relation, division by \(Kn\) forces \(2c=0\) eventually, and coprimality then forces \(n\mid a\) and \(K\mid b\).
This verifies the required escape of the shortest nonzero relation in maximum norm.
The denominator has measure one in multiplicative notation.

For each \(Y\) on the circle, \(C\) has at most one zero in \(Z\), and \(B(Y)\ne0\) since the two roots of \(B\) have modulus \(1/\sqrt2\).
Thus the centered formula applies in \(W\) off a null set and in \(Z\) for all these \(Y\), including boundary zeros.
Subtracting the log moduli from upper bounds permits nonnegative integration in that order.
The last integrand in (13) is finite and bounded since \(1\le |2-Y|\le3\).
In particular the limiting multiplicative measure is positive, so taking logarithms in Lawton's limit is valid.
The squared moduli differ by \(8t(t-1)\) for \(t=\Re Y\), and the bound \(25/9\) on their ratio follows from \(8(t+1)(10-9t)\ge0\).
The gain over the mean \(\log2\) of \(\log|2-Y|\) is at most \(\tfrac14\log(25/9)\) by the half-circle and the square root.
The resulting interval lies strictly in \((1/2,1)\), giving (3) eventually.

### Separate interpolation and the meaning of bounded cost

For every admissible \(a\), the strict degree constraint gives exactly \(M=\lceil ad(x-1)\rceil-1\ge0\) for the largest cofactor degree.
The minimum in (2) is positive and attained by the finite-dimensional norm argument even when \(Q\mid U\).
If \(Q\nmid H\), the normalized interpolants at its roots give the factor \(c_Q^{\deg H-M}/|\operatorname{Res}(Q,H)|\le1\) by primitive division and the integral determinant.
This proves \(A_Q\le b_Q\) with the leading coefficient included.

The lengths in (14) follow from \(\ell(A)=8\), \(\ell(A+A^*)=4\) and the \(n\) terms of the geometric quotient.
The cofactor \(X^K-1\) is squarefree, and \(\bar F=(1+X)^d\) with \(Y_K(1)=K\) odd makes every factor of \(Y_K\) admissible at two.
Their roots are closed under inversion by conjugation.
Thus \(G_0\) works for every exclusion in \(\mathcal S_2\) except \(P\) once \(K/d<x-1\).
For \(x\ge1+\epsilon\), the floor defining \(T\) leaves at least \(d(x-1)/4\) for large \(u\), which implies the second bound in (15).
Both \(m_0/d\) and \(K/d\) tend to zero, giving the other two bounds with the same uniformity.
In (16) the second term costs at most \(2\cdot(m_0/K)\cdot2\cdot(2m_0/T)\cdot4\).
Since \(m_0^2/(Kd)=(K+1)/(8K)\), this is uniformly bounded, and evaluation at one supplies \(A_P\ge\log4\).
Together these bounds control the supremum in (4).

A two-sided bound on every individual logarithmic cost would be false.
For example \(Q=3X^2+2X+3\) is primitive reciprocal and irreducible by its negative discriminant, and \(Q(1)=8\) puts it in \(\mathcal S_2\).
The constant interpolant gives \(A_Q(x)\le\log(64+32n)-\tfrac12 d(x-1)\log3\) by letting \(a\) tend to infinity in (2).
This tends to minus infinity for fixed \(x>1\) and is consistent with the stated supremum.

### Lower bounds and their uniformity

The map \(\beta\mapsto z=\beta^{m_0}\) permutes the nontrivial \(K\)-th roots.
There \(A(z)=A^*(z)=1+z^2\) and the quotient in (14) equals \(n\), giving (17).
The chord bound \(4/K\) and \(n>K^2\) give \(4n|1-z|^2>64\), so subtracting at most two leaves at least \(2n|1-z|^2\).
Neither \(1+z^2\) nor \(1-z\) can vanish, and their products in modulus over each monic irreducible factor are absolute nonzero integer resultants.
Hence (18) holds separately for each factor.
Evaluation on the unit circle and the choice \(H=1\) give the first line of (7) for all \(x>1\).

For maximal \(r\) in \(H=Y_K^rV\), squarefreeness gives a factor \(Q\) absent from \(V\).
The order-\(r\) coefficient at each root of this \(Q\) uses the derivative of the entire \(Y_K\), of modulus \(K/|\beta-1|\), with no factorial.
The product bound therefore gives
\[
  \ell(G)\binom Nr\ \ge\ (2n)^a(K/2)^r .
\]
This proves (20) for \(r>0\) by \(N=adD\) and \(s=r/a\), and gives the zero correction directly for \(r=0\).
Only (19) uses \(H(1)\ne0\), through the nonzero integer \(V(1)\).
For \(0<s\le1\), using \(2\mathrm e d/K\le32\mathrm e K^2\) and \(s\log(1/s)\le1/\mathrm e\) gives \(h\ge 2L-(2L+\log x)s-\log(32\mathrm e)-1/\mathrm e\).
For \(s>1\) the bound (19) suffices.
The lines \(sL\) and \(2L-(2L+\log x)s\) intersect at \(s_x\), giving the lower bound \(2L^2/(3L+\log x)-O(1)\) with an absolute constant for every \(x>1\), including \(x\) arbitrarily close to one.
Odd resultant implies \(H(1)\) odd by the monic reduction, so the bound applies to both restrictions.

### Retention, integral lifting and equality

For \(as\) integral with \(0\le s\le1\), the complement \(J\) has degree \(k=a+a(1-s)(K-1)\) between \(a\) and \(aK\).
Equation (15) gives \(k\le M\) and strict slack in \(\deg U+M<adx\) even at \(s=1\).
The power of the filter at one costs \(K^{as}\) times the \(a\)-th power of the bound in (16).
At a nontrivial root \(\beta\), the quotient of \(Y_K\) by \(X-\beta\) has \(K-1\) coefficients bounded by \(2/|1-\beta|\).
Multiplication by the shifted average gives the additional factor \(2/T\) after cancellation.
The geometric mean loses no further factor since \(|Q(1)|\ge1\).
This gives (24) using \(K/T\le C_\epsilon/(nx)\), including the constant interpolant for \(s=0\) and shared factors of \(U,J\).

In v245 the initial exponent is one, \(q=a\), the total allowance is \(\deg U+M\), the retained divisor is \(Y_K^{as}\) and the remaining product is \(J\).
The initial cofactor \(X^K-1\) is monic and primitive, and irreducibility of \(F\) with \(d>K\) gives coprimality.
The retained divisor has odd resultant, and \(UJ=G_0^a\) gives the required starting degree.
I checked the lifting estimate through the evaluation lattice and the successive quotient maps.
For a monic factor of degree \(e\), the evaluation lattice is generated by the first \(e\) monomials by integral division.
The product of the radii ratios \(P_Q/p_\beta\) is one, with each nonreal pair contributing two real coordinates.
The volume argument gives a nonzero lattice vector, and irreducibility makes all its coordinates nonzero.
The shifted representatives give a basis with the same evaluations as the real cardinal interpolants, in which \((P_Q/p_\beta)^{N-j}p_\beta^{N-j}=P_Q^{N-j}\) controls the weighted norm.
At a prefix \(J^j A\) one divides out that prefix before evaluating, including at a repeated factor.
The degree bound \(jk+\deg A+(N-j)M+2e-2\le NM+2k\) follows from \(k\le M\) and \(\deg A+e\le k\).
The real errors have bounded coordinates while the subtractions use integral representatives multiplied by two.
The \(Nk\) intermediate coordinates and \(N(M-k)+2k+1\) final coefficients give the linear prefactor in (25) at fixed data.

The prescribed residue one ensures \(V_N\ne0\) and odd resultant because \(F\) retains degree modulo two.
Each monic \(Q\mid Y_K\) retains positive degree, so none can divide \(V_N\).
This gives the exact common normalized multiplicity \(s\).
At fixed \(u,x,s,a\) the slack absorbs \(2k\) for large \(N\) and \(\log(C(N+1))/(aN)\) tends to zero.
Thus (26) has a uniform additive error from the filter estimates and \(\log128\), with no uniform threshold in \(N\) required.
Rational approximation of \(s_x\) at fixed \(u,x\) after this limit proves (5) for both prices by inclusion.

At fixed \(x\) the lower bound for \(b_P\) eventually exceeds \(\log128\).
The hypotheses of v246 (2) hold by (3), monicity, irreducibility, reciprocity and the common strict degree constraint.
I checked its reduction to a finite family by the divisors of an initial witness, the individual reversal bound and the primitive common divisor after aligning the exponents.
The integral products span the required real space by successive reduction modulo a maximal-degree member using a coprime linear combination.
Rounding in that basis preserves the prescribed residue with only polynomial loss, and the fixed extra degree vanishes after normalization.
Hence the supremum includes \(b_F=b\) and all the reciprocal exclusions, and only \(P\) can realize it here.
This proves the eventual exact equality in (4) at each fixed \(x\).

### Strict thresholds and unrestricted degree

The set defining \(r_Q\) contains \(G_0\) eventually.
Applying (20) without any restriction at one gives \(s\ge(2L-h_*-O(1))/(2L+\log x)\) when \(s\le1\), hence the claimed uniform lower bound for all the multiplicities.
With \(s=2/3\), \(a=3\), (26) supplies one witness within a fixed \(C_x>0\) above \(h_*\) and with all these multiplicities exact.
The two positive integer exponents of \(F\) permit a dense set of proportions under multiplication of powers.
The stated interval for \(\theta\) lies in \((0,1)\) eventually and reduces the height by more than \(C_x\) from its upper estimate while preserving strict degree.
Every multiplicity becomes \(2/3+\theta/3\), with \(\theta=O_x(1/L)\).
The weights \(\log|Q(1)|\) are nonnegative and sum to \(L\), giving the bounded total error in (7).
For the comparison with v249, \(h_0<h_*=b_P\), every other factor of \(X^K-1\) has price \(2L+O(1)>b_P\) eventually, and \(\deg P=1\).
Thus the displayed sum is precisely the mixed term there, independently of any general criterion in v249.

For either restriction, taking \(x\) down to the actual degree charge from above includes \(D=1\), and approximation at fixed \(x\) gives the other inequality in the two infimum identities.
The inequality \(1/(1+y)\ge1-y\) for \(y=\log x/(3L)\) gives the required lower bound.
For the sum, \(x-\tfrac29\log x\) is bounded below and \(x=2\) gives the upper estimate.
For the maximum, \(x\ge2L/3\) suffices directly and otherwise \(\log x\le\log L\).
At \(x=L/2\) the expansion has remainder \(O((\log L)^2/L)\) after keeping \(-\tfrac29\log(L/2)\), and the main expression eventually exceeds \(L/2\).
Consequently \(\log d=3L+O(1)\) and \(\log\log d=\log L+O(1)\) give both constants in (6).

### Source support and limits

The mathematical texts of v242, v245, v246, v247 and v249 before their assessment histories match the respective digests in R2061, R2065, R2063, R2067 and R2069 with LF endings and a single terminal newline.
Their independent findings cover the unchanged uses specified below.
I used v249 only to identify the comparison in its displayed formulas.
I checked the cited source units and relevant passages of the retained editions.
Lawton's theorem is used at the statement level in Deninger's Theorem 14, without a new audit of Lawton's original proof.
The nonmonic resultant calculation comes from the determinant in v245, since JT26 Lemma 2.2 assumes a monic first polynomial.
I found the source support sufficient for these uses.
I did not review the external works in full, the history of the assignment or any priority claim.

This is a review of a key step under the individual and common contracts.
The example separates the prices with exactly one preceding level of the same degree, where both signs give total logarithmic measure above \(1/2\).
It supplies neither a gap over all nonzero integer polynomials nor arbitrarily small positive total measures.
I make no Claim assessment or Task completion decision.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | The unrestricted alternatives and separate key-step and full-chain review requirements. |
| [Finding](#finding) | [Resumption](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Scope of the question about powers and factors of short multiples. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | Full polynomial domain, leading coefficient, multiplicities and total logarithm for scope comparison only. |
| [Finding](#finding) | [Opening and provenance](../../claims/Yin_C_G0147_v250.md#origin) | Opening assertions, one-sided meaning of bounded costs and the mathematical precedents only. |
| [Finding](#finding) | [Theorem](../../claims/Yin_C_G0147_v250.md#statement) | All definitions, normalizations, hypotheses, thresholds, uniformity, equalities and asymptotics in (1)–(6). |
| [Finding](#finding) | [Allowed factors](../../claims/Yin_C_G0147_v250.md#multiplicities) | Strict infima, nonemptiness, uniformity in the irreducible factor and weighted sum in (7). |
| [Finding](#finding) | [Identities](../../claims/Yin_C_G0147_v250.md#proof) | Division, reversal, signs, evaluations, (8)–(9), translated irreducibility and squaring. |
| [Finding](#finding) | [Powers](../../claims/Yin_C_G0147_v250.md#powers) | Strict depth, all possible torsion ratios, first collision, (10)–(12), full degree and both preimage signs. |
| [Finding](#finding) | [Measure](../../claims/Yin_C_G0147_v250.md#measure) | Fixed specialization, shortest relation, logarithmic limit, boundary zeros, integrations and constants in (13). |
| [Finding](#finding) | [Separate tests](../../claims/Yin_C_G0147_v250.md#separate) | Primitive and nonmonic cases, admissible factors, strict degree and constants in (14)–(16). |
| [Finding](#finding) | [Lower bounds](../../claims/Yin_C_G0147_v250.md#lower) | Each resultant, the whole derivative, zero and large multiplicities, uniform errors and intersection in (17)–(21). |
| [Finding](#finding) | [Filters](../../claims/Yin_C_G0147_v250.md#filters) | The common fraction, both endpoints, degree slack, geometric means and uniform estimates in (22)–(24). |
| [Finding](#finding) | [Integral lift](../../claims/Yin_C_G0147_v250.md#integral) | All substitutions, repeated factors, congruence, exact orders, (25)–(26), ordered limits and eventual equality. |
| [Finding](#finding) | [Forced orders](../../claims/Yin_C_G0147_v250.md#forced) | Unrestricted lower bound, simultaneous upper witnesses, strict mixing and the sum over distinct factors. |
| [Finding](#finding) | [Optimization](../../claims/Yin_C_G0147_v250.md#optimized) | Both restrictions, both infimum identities, asymptotics in (6), separation and the limit of the example. |
| [Finding](#finding) | [Sum price](../../claims/Yin_C_G0147_v242.md#statement) | The restricted pairs and sum in v242 (1) at prime two only. |
| [Finding](#finding) | [Interpolation and maximum](../../claims/Yin_C_G0147_v245.md#statement) | The price in (1), data in (2) and leading coefficient normalization in (3). |
| [Finding](#finding) | [Polynomial facts](../../claims/Yin_C_G0147_v245.md#proof) | Primitive division, resultant determinant, multiplicativity and reduction with one full degree. |
| [Finding](#finding) | [Minimum](../../claims/Yin_C_G0147_v245.md#the-finite-dual) | Attainment and positivity by injectivity and compactness only. |
| [Finding](#finding) | [Evaluation lattices](../../claims/Yin_C_G0147_v245.md#lattice) | Monic factors, conjugate boxes and integral and real representatives in (9)–(10). |
| [Finding](#finding) | [Successive rounding](../../claims/Yin_C_G0147_v245.md#rounding) | Estimate (11) for prescribed residue one through a repeated product in a common space, with constants fixed before repetition. |
| [Finding](#finding) | [Monic reduction](../../claims/Yin_C_G0147_v245.md#sufficiency) | Full degree of the first polynomial, coprimality after reduction and multiplication by the retained divisor. |
| [Finding](#finding) | [Exclusion formula](../../claims/Yin_C_G0147_v246.md#statement) | Definitions and Theorem 1 (2) at modulus two, including the unrestricted term and the full supremum. |
| [Finding](#finding) | [Common divisor](../../claims/Yin_C_G0147_v246.md#proof) | Exact multiplicity, individual reversals, common exponents, content removal and the finite divisor list. |
| [Finding](#finding) | [Spanning and rounding](../../claims/Yin_C_G0147_v246.md#spanning) | Integral products spanning over the reals and the congruence, degree and height bounds for (2). |
| [Finding](#finding) | [Strict infima](../../claims/Yin_C_G0147_v246.md#intervals) | Both identities (10) at the same restriction, including unit degree charge. |
| [Finding](#finding) | [Taylor comparison](../../claims/Yin_C_G0147_v246.md#tower) | The coefficient method only, with the whole geometric sum and the products in (18) checked anew. |
| [Finding](#finding) | [Prototype](../../claims/Yin_C_G0147_v247.md#statement) | The earlier denominator, one squaring and large price as a comparison only. |
| [Finding](#finding) | [Valuation precedent](../../claims/Yin_C_G0147_v247.md#powers) | Normalized valuation and the collision argument only, with the strict inequality and growing range checked in v250. |
| [Finding](#finding) | [Separate and coupled tests](../../claims/Yin_C_G0147_v249.md#statement) | Definitions and comparison with (3)–(5) only, without invoking the proposed formula. |
| [Finding](#finding) | [Mixed term](../../claims/Yin_C_G0147_v249.md#least) | Match of the strict infimum and the terms in (6)–(7) for this particular cofactor, without reliance on Theorem 2. |
| [Finding](#finding) | [Mahler convention](../literature/Den09/Yin_U001.md#mahler-measure) | Haar probability, total root formula, multiplicities and unit-circle zeros, excluding the height identification. |
| [Finding](#finding) | [Den09 normalization](../../literature/pdf/Den09.pdf#page=1) | The preprint definition of the multiplicative measure and its natural logarithm. |
| [Finding](#finding) | [Lawton input](../literature/Den09/Yin_U002.md#den09-u002) | Retained arXiv:0905.0604v1 edition and statement-level inspection only. |
| [Finding](#finding) | [Specializations](../literature/Den09/Yin_U002.md#specializations-and-remaining-source-reports) | Theorem 14 for general Laurent polynomials, including zeros, with maximum-norm relations. |
| [Finding](#finding) | [Theorem 14](../../literature/pdf/Den09.pdf#page=12) | Direct statement check for the triple of exponents in (13) and convergence of the multiplicative measures. |
| [Finding](#finding) | [Centered Jensen formula](../literature/Hay59/Yin_U001.md#hay59-u001) | TIFR edition, Part I, Section 1.2, centered (1.2) on PDF page 8 including boundary zeros and the nonzero center hypothesis. |
| [Finding](#finding) | [Eisenstein criterion](../literature/Con26d/Yin_U001.md#con26d-u001) | Conrad, Theorems 2.1 and 4.1 on pages 2–4, for monic polynomials and the translates used here. |
| [Finding](#finding) | [Resultant convention](../literature/JT26/Yin_U001.md#polynomial-conventions) | Section 2 and the monic illustration on page 5 of the preprint, with the general leading coefficient checked locally. |
| [Finding](#finding) | [R2061](Yin_R_G2061_v1.md#finding) | Independent coverage of v242 (1) at the price definitions only. |
| [Finding](#finding) | [R2065](Yin_R_G2065_v1.md#finding) | Independent coverage of the v245 polynomial facts, minimum, lattice, successive rounding and monic residue condition. |
| [Finding](#finding) | [R2063](Yin_R_G2063_v1.md#finding) | Independent coverage of v246 (2), (10) and the earlier Taylor method at its own scope. |
| [Finding](#finding) | [R2067](Yin_R_G2067_v1.md#finding) | Independent coverage of the v247 comparison and valuation argument at the earlier family only. |
| [Finding](#finding) | [R2069](Yin_R_G2069_v1.md#finding) | Independent coverage of the v249 definitions and mixed term, used only for the comparison. |
