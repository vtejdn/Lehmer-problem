---
author: Yin
---

# Independent review of the dyadic factorization and exceptional fourth roots in C933 v44

<a id="finding"></a>
## Whole-proof finding

At 2026-12-15T19:38 UTC I found the full [statement and argument of C933 v44](../../claims/Yin_C_G0933_v44.md#statement) supported at the stated scope.
The local theorem and coefficient criterion apply to the specified nontorsion algebraic units.
The exact count, separation modulo the ideal and bounds in (8) use the sufficiently large strict records and integer window of (6).
In particular, the maximum of \(W_n(P,3/4)\) there is two in degree \(2\bmod 4\).
The proof gives no record violating the supply proposal and settles neither alternative of Lehmer's problem.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer outside proof development and repair, without collaborator dialogue, development notes or an author defense.
I verified the working file's SHA-256 before inspection as `F1CF243F640B2CE79B39F98C558C2FB296DF9836E3BF8DBE6CC5CACDDE12F1F9`.
This finding covers the 28,798 bytes through line 453, before any assessment append.
The assignment identified the fixed input and the points to test.
I read the applicable rules and Task context, examined the claim with its necessary mathematical inputs and source conventions, and formed my first findings before opening earlier project verdicts.
I then compared the selected decisions, reviews and bindings with the uses below and checked the cited source passages.
There was no local `mathematics/erratum.md`.
This finding makes no Claim or Task decision.

### The two possible pairs of fourth roots

The ratio \(z/x\) lies in \(K\) and has fourth power one.
It is a unit, as are \(x,z\) and their inverses, and \(z^2=\pm x^2\) belongs to \(R\).
Expansion gives \(4(b_z^2-1)=(z^4-1)F(z)\).
Since \(U\ne1\), cancellation in the field gives precisely the condition \(F(z)\in4O\) for the ideal congruence.
It also gives \(b_z^2\in O\), hence \(b_z\in O\) by integral closure.
The identities \(F(-z)-F(z)=-4z\) and \(b_{-z}=z^2-1-b_z\) preserve the two separate memberships.
At \(ix\) the expressions are \(3-x^2+2ix\) and \(2b_{ix}=ix(1-x^2)-(1+x^2)\), so (10) tests the second pair without dividing in \(R\) by \(i\).

At each prime above two use \(v(2)=1\).
In \((z+1)^2+2\) the two valuations must tie to give valuation at least two.
Thus \(v(z+1)=v(z-1)=1/2\), and subtraction of \(2(z+1)\) from \(F(z)\) gives \(v(z^2+1)=3/2\).
In particular \(v(U-1)=5/2\) and the integral lifts \(b_z\) are units at these primes.
For the first pair \(v(x-1)=1/2\).
For the second, \(v(x-1)+v(x+1)=3/2\), and unequal valuations would have minimum one by subtraction, giving sum greater than two.
Thus both are \(3/4\), excluding coexistence of the two pairs.
In the residue field \((\bar\alpha^u)^s=1\) forces \(\bar\alpha^u=1\) by injectivity of Frobenius.
Whenever \(v(y^2-1)<1\) for a unit in the chain, \(v(y-1)\) and \(v(y+1)\) agree and are half this value.
Reversing all \(a\) squarings, including \(a=0\), gives \(c/E\) in lowest terms, so \(E\mid e_{\mathfrak p}\).

### The power order and the full ring at two

Monic division gives \(R/2R=\mathbb F_2[X]/(\bar P)\).
There \(2b_z\) vanishes by the power-order hypothesis.
In the first row the reduced numerator is \((1+x)^3\).
In the other row the square of \(2b_z+1+x^2\) equals \(-x^2(1-x^2)^2\) in \(R\) before reduction.
Moving the two sides together modulo two gives \((1+x^2)^3=(1+x)^6=0\).
Since \(X^m+1=(X^u-1)^s\) modulo two, the exponents on \(X^u-1\) are \(3s\) and \(6s\), both given by \(3E/2\) in their respective rows.
Since \(X^u-1\) is squarefree, this bounds every multiplicity in (11).

Multiplication by \(\alpha\) on \(O\) has characteristic polynomial \(P\), as the rational power basis shows after extension to \(\mathbb Q\).
Reducing an integral matrix on \(O\) preserves the characteristic polynomial modulo two.
The prime-power factors of \(O/2O\) admit the full filtrations of lengths \(e_{\mathfrak p}\) even at primes dividing the index.
On each successive quotient, multiplication by the residue of \(\alpha\) has characteristic polynomial \(\phi_{\mathfrak p}^{f_{\mathfrak p}/\deg\phi_{\mathfrak p}}\) by restriction of scalars from its generated subfield.
This gives (12) with all contributions, including any repeated residue polynomial.
Each nonzero contribution is a multiple of \(E\) and \(3E/2<2E\).
Consequently there is exactly one prime per factor, with \(e_{\mathfrak p}=E\) and \(f_{\mathfrak p}=\deg\phi_{\mathfrak p}\).
This excludes higher ramification and excess residue degree without a monogeneity assumption on \(O\).
The integer order of \(\alpha^u-1\) is \(c\) at each such prime, giving \(v_2(N(\alpha^u-1))=c\sum f_{\mathfrak p}=cr\).

For a monic lift \(\Phi\) of \(\phi_{\mathfrak p}\), write \(X^u-1=\Phi B+2C\) as in v44.
The complementary factor \(B(\alpha)\) is a local unit by squarefreeness.
The error \(2C(\alpha)\) has valuation at least one, strictly above \(c/E\).
Hence \(v(\Phi(\alpha))=c/E\).
The factor \(V(\alpha)\) remaining after extraction of \(\phi_{\mathfrak p}^j\) is a unit at \(\mathfrak p\).
Adding an element of \(2O_{\mathfrak p}\) preserves a valuation \(jc/E<1\) and preserves vanishing modulo two whenever \(jc/E\ge1\), including equality.
The zero reduction vanishes everywhere.
Intersecting the coprime local kernels gives (4), with image dimension \(r\lceil E/c\rceil\).

The additive quotient \(O/(R+2O)\) has order \(2^{d-t}\) and is an image of \(O/R\).
For \(c=1\) the reduced inclusion is invertible, so its lattice determinant gives odd index and \(R\cap 2^kO=2^kR\) by absence of \(2^k\)-torsion in \(O/R\).
For \(c=3\), \(E\ge4\) is even and \(\lceil E/3\rceil\le E/2\).
The identity \((i-1)^2=-2i\) gives \(v(i-1)=1/2\).
Every valuation below one of a nonzero element of \(R\) here has the form \(3j/E\), which cannot equal \(1/2\) since \(E\) is a power of two.
Thus \(i\notin R\) in this row.

### Coefficients and both signs

Only the first row uses the odd index to pass from \(F(x)\in4O\) to \(F(x)\in4R\).
Monic division identifies this with (13).
The top term cancels in \(\partial A\), and replacing \(A\) by \(A+2V\) of the same monic degree preserves \(\mathcal D(A)\bmod4\).
The product rule for \(\partial\) uses the sum of degrees, so the cross term in twice the square vanishes modulo four.
For \(W^u-1\) the derivative expression is \(-u\).
The middle coefficient \(-2\) reduces to \(2\) and \(1+2u^2\) reduces to \(3\).
Substitution \(W=X^s\) gives the two coprime reductions since Frobenius raises each original factor to its \(s\)-th power before the square.
In the comparison of monic factorizations the corrections have strictly smaller degrees.
Reducing their linear relation modulo \(G_0\) kills \(\bar V\) by coprimality and the degree bound, and then \(\bar W_1=0\).
A monic constant complement has zero correction.
This proves necessity and independence of the lift in (5).

Conversely the product gives \(F(x)\in4R\), and \(F(-x)=F(x)-4x\) gives the other sign.
Equation (3) gives \(x^2-1\in2R\).
For \(D=(x^2-1)/2\) the two numerators after doubling \((1\pm x)D\pm x\) are exactly \(\pm x^3+x^2\pm x-1\).
Thus the two values belong to \(R\), as do their quotients \(F(\pm x)/4\).
This converse concerns the first pair only.

### Records, uniform bounds and ternary values

Below the stated threshold the record has unit endpoints, since a zero root is removable and an absolute endpoint at least two costs at least \(\log 2\).
A proper factorization would give a lower-degree positive competitor.
Smyth's strict inequality therefore gives reciprocity, with constant term one and no root fixed by inversion.
For \(L=\mathbb Q(U)\), the extensions of any embedding of \(L\) agree on the modulus of \(\alpha\).
Their product in \(\gamma=N_{K/L}\alpha\) gives \(\mu=[L:\mathbb Q(\gamma)]m(\gamma)\).
A proper \(L\) would give a lower-degree competitor even at equality.
This proves \(\mathbb Q(U)=K\).

I checked the use of C933 v40 at \(\rho=3/4,\ \kappa=1\).
Its classification concerns nonzero field values up to sign with the congruence in \(O\).
Each value satisfies \(b^2=1\) or \(b^2=U\), or agrees up to sign with the cubic in (6) of v40.
In the last case closure under negation places the specified \(b_z\) in the word set, hence in \(R\).
For \(w^k=U\) in \(K\), both \(w\) and its inverse are integral by monic equations.
The Bézout combination has \(k\)-th power \(\alpha^{\gcd(n,k)}\), hence positive total log measure at most \(\gcd(n,k)\mu/k\).
Competitors of degree exactly \(d\) count, forcing \(k\mid n\) for both \(k=2,4\).
The constant and, for even \(n\), \(\alpha^{n/2}\) have admissible monomials and distinct squares.
When \(4\mid n\), \(\mathbb Q(z)\) contains \(U\), so \(z\) has degree \(d>3\).
Writing \(x^2\) as \(z^2\) or \(-z^2\), the four polynomials in (7) are nonzero and pairwise distinct up to sign.
For the cubic pair the sum and difference are \(z^2-1\) and \(z^3+z\).
No such polynomial of degree at most three vanishes at \(z\).
These facts give both directions of (6), counting the qualifying roots separately only when the corresponding words exist.

Voutier gives \(\mathcal H=n\mu/d\ge d\mu>2d/\log^3(3d)\).
Hence \(\log(n+1)=o(\mathcal H)\) uniformly up to \(2d^2\).
The embedding bound for (7) costs \(\log 2\) above \(3\mathcal H/4\), and a ternary word costs at most \(\log(n+1)\).
Both fit the margin \(\mathcal H/20\) eventually.
For each nonzero integral value the normalized log norm is at most its height.
This checks both conditions of the list, regardless of digit existence for (7).
A collision up to sign modulo \(I\) would give a nonzero integral multiple of \(U-1\) with log absolute norm at most \(3n\mu/4+d\log 4\).
Its absolute norm must be at least the absolute norm of \(U-1\).
After division by \(n\mu\) the upper bound tends uniformly to \(3/4\), while the lower bound tends to one by C933 v41.
A single absolute threshold suffices for the classification, size, degree and separation checks.

In (14) the four exponents are distinct since \(m>0\).
The sum realizing (14) has coefficients \(\pm1\) there by parity and size, and \(0,\pm2\) elsewhere.
Subtracting from either \(T_\epsilon\) and halving gives ternary coefficients with the same degree bound, and both multiples vanish at \(\alpha\).
For a single sign, monic division gives \(P\mid T_\epsilon-2f_\epsilon\) from equality of values.
Conversely the required reduction and coefficient bounds make \((T_\epsilon-G)/2\) an admissible word.
This proves the individual equivalence and the simultaneous sufficiency, with addition in \(\mathbb F_2[X]\) before any reduction by \(\bar P\).
Neither a necessity claim for (14) nor a digit test for \(ix\) follows.

### Periods and the obstruction in degree two modulo four

The constant coefficient is a unit, so multiplication by \(\alpha\) is invertible modulo \(2R\).
In \(\mathbb F_2[X]\), \(H^E\mid X^{2^b v}-1\) for odd \(v\) precisely when \(o\mid v\) and \(2^b\ge E\), by the simple roots of \(X^v-1\).
This gives order \(Eo\) in \(R/2R\) even when the map to \(O/2O\) has a kernel.
The common multiplicity fixes \(E\) and \(H\).
The fixed image dimension distinguishes the rows and fixes \(s\).
Since \(o\mid u\) and \(o\) is odd, all qualifying periods are \(4so\) times odd integers.
In the first row replacing \(u\) by any positive odd multiple of \(o\) preserves (3) and (5), with no extension of the word count outside its range.

For C904 v48 take \(p=2\), substitution exponent \(E\), \(B=r\) and full overlap, since \(H(X^E)=H(X)^E=\bar P\) and \(Er=d\).
Strict minimality includes lower-degree monic competitors.
For \(d>10\) the degree-ten ceiling used there leaves a positive coefficient by \(19^4<2\cdot16^4\), giving \(E\ll\log(2d)\).
In C904 v47 the binomial \(X^{Eo}-1\) has two terms over \(\mathbb F_2\), width \(Eo\) and gcd degree \(d\) with multiplicity.
Thus (1) gives \(Eo\mu/d\gg1\) with absolute constants.
The upper bound follows from \(Eo\le4su=n\).
Both estimates allow arbitrary residue degrees and repeated factors of \(\bar P\).

The second row gives \(4s\mid d\) immediately.
In the first, \(A(0)\) is odd and the constant coefficient in (5) gives \(1\equiv1+2r^2\bmod4\).
Thus \(r\) is even and \(4s\mid d\) again.
When \(d\equiv2\bmod4\), (6) now counts one class at every odd period and two at every even period in the window, including \(d^2\).
For \(\mu\le(\log2)/3\) the proposed floor in v40 (17) is at least three, and for \(\mu\le(\log2)/5\) it is at least five.
The exact negation requires one eligible record with strict failure at every integer period in its window.
The degree restriction with the first bound would suffice, but the proof exhibits no such record.
Even such a witness would give no sequence of positive total logarithmic Mahler measures tending to zero.

### Sources and limits of reuse

I found adequate source identification and applicability for the uses above.
I checked the two Stacks passages, Hungerford III.2.27 and Sutherland's Lecture 6 at the locators below.
The integral closure over \(\mathbb Z_{(2)}\) is the localization of \(O\) at the odd integers by clearing denominators in a monic equation.
The extension is finite separable, the prime powers are pairwise comaximal in a unital ring, and elements outside the corresponding prime act invertibly on each primary quotient.
The determinant argument for the index uses \(R\) only as a full sublattice.
Hensel factorization identifies the lifting principle, while the formula and uniqueness at precision four are proved in v44.

The mathematical prefixes of C933 v35, v40 and v41 match the digests in R1890, R1947 and R1949 respectively.
I used the earlier findings only for the indicated unchanged arguments and checked their interfaces here.
I accept Ope26u relative Theorem B at revision `0a7d702ba75db81ba09de7600adeefcd637588c1` at the recorded external scope.
The source unit matches the digest in R1812 and R1818.
Taking both fields equal to the actual field gives relative degree one and zero relative ramification charge.
The height counts all embeddings with one division by the degree, and the radical counts each contributing prime once.
The polynomial precedes the field and the cost constant is uniform for a fixed positive rate.
The triple has no exception.
For the quadruple v40 retains the exceptional equation and analyzes its components, without any minimality assertion.
At \(\kappa=1\) the field error relative to \(\mathcal H\) for a fixed extension of constants is \(O(d^{3/2}(1+\log^4(3d))/n)=o(1)\).
In v41 the unit triple bounds the normalized radical by \(\log|N(U-1)|/d\).
The lower limit of the norm ratio is at least \(1/(1+\varepsilon)\) for each fixed \(\varepsilon>0\) before letting it decrease to zero.
The upper bound is \(1+\log 2/\mathcal H\).
Only the triple enters that norm limit, while v40 uses both arities.
The local assertions (1)–(5) and construction of the words from (14) are independent of this external inequality.
I used the cited source inspections without a new full audit of external proofs or a kernel replay.

The last column of multiplication by the marked generator in its rational power basis gives every nonleading coefficient with reversed sign.
Its restriction to the reciprocal perturbations is injective of rank \(d/2\).
This verifies the observation requirement independently of the dimension \(t\), and gives no recovery claim from the local tests alone.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C933 v44 statement](../../claims/Yin_C_G0933_v44.md#statement) | Entire setup, the two orders, heights, words, fourth roots and both theorems with their quantifiers. |
| [Finding](#finding) | [Power-order theorem](../../claims/Yin_C_G0933_v44.md#local) | Both rows of (2), (3)–(4), local degrees, bijection, norm, rank and index. |
| [Finding](#finding) | [Coefficient criterion](../../claims/Yin_C_G0933_v44.md#converse) | Both directions of (5), choice of lift and both integral quotients. |
| [Finding](#finding) | [Record conclusions](../../claims/Yin_C_G0933_v44.md#records) | Full (6)–(8), absolute threshold, window, sign classes, periods and the degree restriction. |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0933_v44.md#provenance) | Identification of the prior calculations and comparisons only. |
| [Finding](#finding) | [Dyadic proof](../../claims/Yin_C_G0933_v44.md#proof) | Entire passage from the fourth-root condition through local orders and the index. |
| [Finding](#finding) | [Signs and units](../../claims/Yin_C_G0933_v44.md#signs) | Expansion (9), test (10), both pairs, all dyadic primes and every squaring step. |
| [Finding](#finding) | [Multiplicity bounds](../../claims/Yin_C_G0933_v44.md#multiplicities) | Reduction in the power order, (11), the full filtration (12), higher ramification and norms. |
| [Finding](#finding) | [Local kernels](../../claims/Yin_C_G0933_v44.md#rank) | Local units, lifted factors, zero and equality cases, intersection, index, saturation and exclusion of \(i\). |
| [Finding](#finding) | [Calculation modulo four](../../claims/Yin_C_G0933_v44.md#mod-four) | Monic division, product rule, signs, coprime uniqueness including constant complement and both converse evaluations. |
| [Finding](#finding) | [Field and residue values](../../claims/Yin_C_G0933_v44.md#values) | Classification, both descents, field degree, both list bounds, distinctness and the uniform norm comparison. |
| [Finding](#finding) | [Digit tests](../../claims/Yin_C_G0933_v44.md#ternary) | Both signs from (14), degree, parity, evaluation and both implications for an individual word. |
| [Finding](#finding) | [Period argument](../../claims/Yin_C_G0933_v44.md#periods) | Exact order in the power order, both modular estimates, odd multiples, constant coefficient and attainment at the even endpoint. |
| [Finding](#finding) | [Inputs and limits](../../claims/Yin_C_G0933_v44.md#sources) | Source roles, full arithmetic observation, exact negation of the supply proposal and limits for G0001. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | Definition (9), attainment, strict improvement, unit and reciprocal reduction and all-power degree. |
| [Finding](#finding) | [C933 v35 decision](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | Selected record subsection and review only. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Independent coverage and digest of v35 at the record reduction. |
| [Finding](#finding) | [R1890 record argument](Yin_R_G1890_v1.md#records-and-the-variable-rank) | All integer competitors, the strict threshold and the norm descent. |
| [Finding](#finding) | [C231 v1](../../claims/Yin_C_G0231_v1.md#statement) | Part D for degree-lowering powers of units. |
| [Finding](#finding) | [C231 v1 argument](../../claims/Yin_C_G0231_v1.md#argument) | The norm-product portion of the retained proof only. |
| [Finding](#finding) | [C231 v1 descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Equations (17)–(19), common moduli, extension multiplicities and possible equality. |
| [Finding](#finding) | [C231 v1 decision](../../claims/Yin_C_G0231_v1.md#decision-complete-retained-proof-adoption) | Selection of the norm proof and its self-review. |
| [Finding](#finding) | [R515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | Self-review of the embedding-product identity, checked directly here. |
| [Finding](#finding) | [C933 v40](../../claims/Yin_C_G0933_v40.md#statement) | Marked unit, field, heights and normalized log norm. |
| [Finding](#finding) | [C933 v40 lists](../../claims/Yin_C_G0933_v40.md#lists) | Both size tests, integrality, distinct lifts and the finite parametrizations used for words. |
| [Finding](#finding) | [C933 v40 words](../../claims/Yin_C_G0933_v40.md#words) | Reciprocal hypothesis, signs, nonzero values and endpoint classification (5)–(6). |
| [Finding](#finding) | [C933 v40 height input](../../claims/Yin_C_G0933_v40.md#proof) | Projective normalization and the two arities in (7). |
| [Finding](#finding) | [C933 v40 field cost](../../claims/Yin_C_G0933_v40.md#cost) | Fixed extension of constants, discriminant, height growth and (8) at \(\kappa=1\). |
| [Finding](#finding) | [C933 v40 exceptional equation](../../claims/Yin_C_G0933_v40.md#pullback) | Nonzero four-term tuple, radical bound, homogeneous pullback and finite exceptional fibers. |
| [Finding](#finding) | [C933 v40 simple divisors](../../claims/Yin_C_G0933_v40.md#simple) | Unit triple with fixed nonzero constant and order of limits. |
| [Finding](#finding) | [C933 v40 curves](../../claims/Yin_C_G0933_v40.md#curves) | Finite components and the smooth model in characteristic zero. |
| [Finding](#finding) | [C933 v40 interpolation](../../claims/Yin_C_G0933_v40.md#interpolation) | Dimension and strict height saving at a defective fiber. |
| [Finding](#finding) | [C933 v40 specialization](../../claims/Yin_C_G0933_v40.md#specialization) | Integral values, denominator identities and exclusion of poles and ramification. |
| [Finding](#finding) | [C933 v40 parameters](../../claims/Yin_C_G0933_v40.md#parameters) | Two remaining fibers and the finite collection of Laurent parametrizations. |
| [Finding](#finding) | [C933 v40 height and norm](../../claims/Yin_C_G0933_v40.md#units) | Extreme exponents and the unit case in the list. |
| [Finding](#finding) | [C933 v40 count](../../claims/Yin_C_G0933_v40.md#orders) | Scope of the parameter bound, with no numerical threshold used here. |
| [Finding](#finding) | [C933 v40 signs](../../claims/Yin_C_G0933_v40.md#positive) | Word growth, two coset cases, cubic form and exclusions at three and two. |
| [Finding](#finding) | [C933 v40 dyadic condition](../../claims/Yin_C_G0933_v40.md#dyadic) | Valuations at each prime for a qualifying fourth root. |
| [Finding](#finding) | [C933 v40 proposal](../../claims/Yin_C_G0933_v40.md#supply) | Fourth-power descent, conjectural (17), floor, integer window and exact negation. |
| [Finding](#finding) | [C933 v40 decision](../../claims/Yin_C_G0933_v40.md#decision-uniform-small-lifts) | Selection of the classification and scope of the proposed lower bound. |
| [Finding](#finding) | [R1947](Yin_R_G1947_v1.md#finding) | Independent coverage of v40 at the classification, source inputs, dyadic condition and supply limits. |
| [Finding](#finding) | [C933 v41](../../claims/Yin_C_G0933_v41.md#statement) | Original field and unnormalized logarithm of the absolute norm. |
| [Finding](#finding) | [C933 v41 range](../../claims/Yin_C_G0933_v41.md#asymptotic) | Growing-period range only, without invoking the word grid. |
| [Finding](#finding) | [C933 v41 norm limit](../../claims/Yin_C_G0933_v41.md#norm) | Discriminant cost, triple, uniform comparison and limit order before the grid application. |
| [Finding](#finding) | [C933 v41 decision](../../claims/Yin_C_G0933_v41.md#decision-grid-rigidity) | Selection of the norm argument and its reviewed scope. |
| [Finding](#finding) | [R1949](Yin_R_G1949_v1.md#finding) | Independent evidence for the uniform norm ratio and its external input only. |
| [Finding](#finding) | [C904 v48](../../claims/Yin_C_G0904_v48.md#statement) | Second consequence of (1) with prime two, full overlap, exponent \(E\) and degree \(r\). |
| [Finding](#finding) | [C904 v48 higher congruences](../../claims/Yin_C_G0904_v48.md#jets) | Full blocks, centered evaluation and norm bounds with repeated factors. |
| [Finding](#finding) | [C904 v48 optimization](../../claims/Yin_C_G0904_v48.md#records) | Power degree, rounding and absolute degree-ten ceiling. |
| [Finding](#finding) | [C904 v48 decision](../../claims/Yin_C_G0904_v48.md#decision-logarithmic-modular-powers-and-bounded-relative-index) | Adoption of the modular substitution estimate and its inputs. |
| [Finding](#finding) | [R562 v1675](Yin_R_G0562_v1675.md#finding) | Independent review of the higher congruences and record specialization only. |
| [Finding](#finding) | [C904 v47](../../claims/Yin_C_G0904_v47.md#statement) | Bound (1) at two terms, width \(Eo\) and full gcd degree. |
| [Finding](#finding) | [C904 v47 depth](../../claims/Yin_C_G0904_v47.md#depth) | Modular nullity and truncated valuations including exact zeros. |
| [Finding](#finding) | [C904 v47 auxiliary polynomial](../../claims/Yin_C_G0904_v47.md#auxiliary) | Index, coset collision and coefficient bound. |
| [Finding](#finding) | [C904 v47 norm comparison](../../claims/Yin_C_G0904_v47.md#comparison) | Nonzero norm and sparse annihilator alternatives with absolute constants. |
| [Finding](#finding) | [C904 v47 decision](../../claims/Yin_C_G0904_v47.md#decision-positive-rank-sparse-modular-relation) | Selection of (1) and the two evaluation alternatives. |
| [Finding](#finding) | [R562 v1671](Yin_R_G0562_v1671.md#finding) | Independent evidence for multiplicities and both alternatives of the modular bound. |
| [Finding](#finding) | [C904 v2](../../claims/Yin_C_G0904_v2.md#modular) | Kernel of multiplication with multiplicities in the polynomial quotient. |
| [Finding](#finding) | [C904 v2 decision](../../claims/Yin_C_G0904_v2.md#decision-modular-window-lower-bound) | Selection of the nullity calculation. |
| [Finding](#finding) | [R562 v1281](Yin_R_G0562_v1281.md#finding) | Independent check of the kernel dimension. |
| [Finding](#finding) | [C904 v44](../../claims/Yin_C_G0904_v44.md#determinant) | Centered coefficient estimate at normalized conjugate evaluations. |
| [Finding](#finding) | [C904 v44 decision](../../claims/Yin_C_G0904_v44.md#decision-prime-power-returns-and-derivative-primes) | Selection of the centered estimate. |
| [Finding](#finding) | [R562 v1670](Yin_R_G0562_v1670.md#finding) | Independent check of the variance and collision calculation. |
| [Finding](#finding) | [C345 v264](../../claims/Yin_C_G0345_v264.md#labels) | Degree and height of a torsion-quotient class product for a unit. |
| [Finding](#finding) | [C345 v264 decision](../../claims/Yin_C_G0345_v264.md#decision-alternating-sections-mahler-spectrum-reviewed) | Selection of the class-product argument. |
| [Finding](#finding) | [R562 v264](Yin_R_G0562_v264.md#finding) | Independent check of multiplicities and compression only. |
| [Finding](#finding) | [C904 v5](../../claims/Yin_C_G0904_v5.md#record) | Positive degree-ten competitor below 19/16 in multiplicative measure. |
| [Finding](#finding) | [C904 v5 decision](../../claims/Yin_C_G0904_v5.md#decision-end-block-measure) | Selection of the competitor calculation. |
| [Finding](#finding) | [R562 v1291](Yin_R_G0562_v1291.md#finding) | Independent check of the endpoint signs and unique exterior root input. |
| [Finding](#finding) | [MRW08](../literature/MRW08/Yin_U001.md#degree) | Identification of the exterior root on p. 2 only, with no catalogue exhaustion used. |
| [Finding](#finding) | [C345 v186](../../claims/Yin_C_G0345_v186.md#statement) | Rational annihilator estimate (1) at actual width and effective support. |
| [Finding](#finding) | [C345 v186 phase bound](../../claims/Yin_C_G0345_v186.md#primitive-phase) | Multiplicity under powers, unit norm descent and diagonal error. |
| [Finding](#finding) | [C345 v186 radial bound](../../claims/Yin_C_G0345_v186.md#radial) | Reversal at exterior roots and averaging the clipped bound. |
| [Finding](#finding) | [C345 v186 Fourier bound](../../claims/Yin_C_G0345_v186.md#comparison) | Positive constant term and reduction to effective support. |
| [Finding](#finding) | [C345 v186 decision](../../claims/Yin_C_G0345_v186.md#decision-quadratic-sparse-divisor-reviewed) | Selection of the scalar estimate and its inputs. |
| [Finding](#finding) | [R562 v186](Yin_R_G0562_v186.md#quadratic-divisor) | Independent coverage of the rational width estimate used by C904 v47. |
| [Finding](#finding) | [C345 v108](../../claims/Yin_C_G0345_v108.md#phases) | First harmonic of (3) at the actual powered degree. |
| [Finding](#finding) | [C345 v108 decision](../../claims/Yin_C_G0345_v108.md#decision-cyclotomic-parent-exclusion-reviewed) | Selection of the discriminant estimate. |
| [Finding](#finding) | [R562 v108](Yin_R_G0562_v108.md#cyclotomic-parent-exclusion) | Independent check of the smoothed energy inequality. |
| [Finding](#finding) | [C855 v2](../../claims/Yin_C_G0855_v2.md#statement) | Part A for the nontorsion norm unit in the phase estimate. |
| [Finding](#finding) | [C855 v2 decision](../../claims/Yin_C_G0855_v2.md#decision-whole-independent-review-2026-11-04) | Selection of the quadratic floor at its reviewed scope. |
| [Finding](#finding) | [R1086](Yin_R_G1086_v1.md#raw-p2-whole) | Existing independent support for the unit floor and degree descent, without a new capacity audit. |
| [Finding](#finding) | [C910 v16](../../claims/Yin_C_G0910_v16.md#statement) | Even reciprocal input and scope of the rank comparison. |
| [Finding](#finding) | [C910 v16 observations](../../claims/Yin_C_G0910_v16.md#observations) | Rational perturbation space and injectivity of the complete coefficient vector. |
| [Finding](#finding) | [C910 v16 decision](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Identification of the reviewed observation test. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent evidence at the rank convention only. |
| [Finding](#finding) | [C917 v223 sources](../../claims/Yin_C_G0917_v223.md#sources) | Identification of the prime-power and ideal norm inputs. |
| [Finding](#finding) | [C917 v223 decision](../../claims/Yin_C_G0917_v223.md#decision-compatible-period-roots) | Selection of the cited source interfaces. |
| [Finding](#finding) | [R1937](Yin_R_G1937_v1.md#finding) | Earlier independent checks of ideal arithmetic and full input. |
| [Finding](#finding) | [C198 v1](../../claims/Yin_C_G0198_v1.md#trace-order-local-image-exact-kernel) | Provenance of the local kernel calculation only, without trace hypotheses. |
| [Finding](#finding) | [C198 v1 decision](../../claims/Yin_C_G0198_v1.md#decision-current-local-trace-proof-homes) | Identification of the older proof and review only. |
| [Finding](#finding) | [R480](Yin_R_G0480_v1.md#dyadic-trace-order-image-whole-finding) | Older kernel binding with unknown relationship, supplying no independent coverage here. |
| [Finding](#finding) | [C917 v204](../../claims/Yin_C_G0917_v204.md#littlewood) | Comparison with the common binary subspace for shifted Littlewood multiples. |
| [Finding](#finding) | [C917 v204 period](../../claims/Yin_C_G0917_v204.md#period) | Meaning of odd-coefficient multiples and the ambient binary subspace. |
| [Finding](#finding) | [C917 v204 family](../../claims/Yin_C_G0917_v204.md#family) | Containment versus integral realization, for comparison only. |
| [Finding](#finding) | [C917 v204 decision](../../claims/Yin_C_G0917_v204.md#decision-binary-rank) | Identification of the earlier comparison. |
| [Finding](#finding) | [R1913](Yin_R_G1913_v1.md#finding) | Scope of the independent Littlewood comparison only. |
| [Finding](#finding) | [C345 v216](../../claims/Yin_C_G0345_v216.md#lifts) | Coprime correction map for comparison with the proof modulo four. |
| [Finding](#finding) | [C345 v216 decision](../../claims/Yin_C_G0345_v216.md#decision-local-one-share-reviewed) | Identification of the prior coefficient calculation. |
| [Finding](#finding) | [R562 v216](Yin_R_G0562_v216.md#simultaneous-lifts) | Prior independent check of coefficient corrections and Hensel attribution only. |
| [Finding](#finding) | [Smy08 inspection](../literature/Smy08/Yin_U001.md#smy08-u001) | Edition and extent of inspection for the normalization only. |
| [Finding](#finding) | [Smy08 heights](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Natural logarithms, all embeddings, total measure, positivity and absolute height. |
| [Finding](#finding) | [Smy08 original](../../literature/pdf/Smy08.pdf#page=1) | Printed pp. 322–323, (2)–(5), through the retained inspection. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | Published pp. 169–175 and depth of the existing inspection. |
| [Finding](#finding) | [Smy71 threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict multiplicative threshold on the irreducible monic unit. |
| [Finding](#finding) | [Smy71 limits](../literature/Smy71/Yin_U001.md#smy71-assessment-and-use) | The constant endpoint of the coefficient lemma is outside the theorem application. |
| [Finding](#finding) | [Vou96 edition](../literature/Vou96/readme.md#edition) | Author manuscript and page numbering for Corollary 2. |
| [Finding](#finding) | [Voutier](../literature/Vou96/Yin_U001.md#height) | Corollary 2 for the original nontorsion unit of degree at least two. |
| [Finding](#finding) | [Voutier original](../../literature/pdf/Vou96--arxiv-v1.pdf#page=4) | Author edition p. 4 through the recorded statement check. |
| [Finding](#finding) | [The26b local algebra](../literature/The26b/Yin_U001.md#the26b-u001) | Finite separable extension at two, discrete valuation rings and degree sum. |
| [Finding](#finding) | [Stacks 09E8](../../literature/pdf/The26b/tag-09E8-20261015.html#09E8) | Remark 15.113.6 for the localization at two, including all primes and ramification. |
| [Finding](#finding) | [The26b curve input](../literature/The26b/Yin_U006.md#the26b-u006) | Smooth model over a perfect field and finiteness of integral closure at the scope used in v40. |
| [Finding](#finding) | [BGH21](../literature/BGH21/Yin_U001.md#normalization) | Integer order versus valuation normalized at two and absolute prime norm. |
| [Finding](#finding) | [Hun74 edition](../literature/Hun74/readme.md) | Identification of the retained book only. |
| [Finding](#finding) | [Hungerford](../../literature/pdf/Hun74.pdf#page=158) | III.2.27, printed p. 132, both ideal comaximality and the condition on the square of the ring. |
| [Finding](#finding) | [Sut21c edition](../literature/Sut21c/readme.md) | Lecture 6 dated 27 September 2021 and page mapping. |
| [Finding](#finding) | [Sutherland title](../../literature/pdf/Sut21c.pdf#page=1) | Lecture date and determinant convention. |
| [Finding](#finding) | [Sutherland principal norms](../../literature/pdf/Sut21c.pdf#page=4) | Propositions 6.6 and 6.7 for principal ideals and multiplicativity. |
| [Finding](#finding) | [Sutherland prime norms](../../literature/pdf/Sut21c.pdf#page=5) | Theorem 6.10 and the residue degree above two. |
| [Finding](#finding) | [Sutherland lattices](../../literature/pdf/Sut21c.pdf#page=7) | Proposition 6.12 and the lattice rank in its proof. |
| [Finding](#finding) | [Sutherland indices](../../literature/pdf/Sut21c.pdf#page=8) | End of the determinant argument, Remark 6.13 and the distinction between an integral basis and a power basis. |
| [Finding](#finding) | [Dedekind–Kummer scope](../literature/Sut21c/Yin_U001.md#sut21c-u001) | The monogenic hypothesis of Theorem 6.14, for comparison only. |
| [Finding](#finding) | [The26b lifting attribution](../literature/The26b/readme.md#lifting-a-coprime-factorization) | Location of the retained coprime factorization statement. |
| [Finding](#finding) | [Stacks 03QD](../../literature/pdf/The26b/03QD--20261117.html) | Section 59.32, item (f) before Definition 59.32.2, existence only. |
| [Finding](#finding) | [Ope26u revision](../literature/Ope26u/readme.md#edition) | Family 383, relative Theorem B, solution versus challenge. |
| [Finding](#finding) | [Ope26u source unit](../literature/Ope26u/Yin_U001.md#ope26u-u001) | The recorded revision for the two arities in v40 and the triple in v41. |
| [Finding](#finding) | [Equal fields](../literature/Ope26u/Yin_U001.md#equal-field) | Relative degree one, zero ramification cost, exceptional polynomial and uniform quantifiers. |
| [Finding](#finding) | [Projective normalization](../literature/Ope26u/Yin_U001.md#normalization) | Embedding multiplicities, finite minimum orders and one charge per prime. |
| [Finding](#finding) | [External evidence](../literature/Ope26u/Yin_U001.md#evidence) | Inspected interfaces and published comparison limits, excluding minimality of the four-term exceptional set. |
| [Finding](#finding) | [R1812](Yin_R_G1812_v1.md#finding) | Independent external input check for the triple only. |
| [Finding](#finding) | [R1818](Yin_R_G1818_v1.md#finding) | Independent check of both arities, uniform field cost and external evidence boundary. |
| [Finding](#finding) | [Source identities](../../literature/references.bib) | Bibliographic identification of the cited height, arithmetic, lifting and relative inequality sources. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected unrestricted objective only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive normalization, unrestricted alternatives and completion limits for comparison. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | All nonzero integer polynomials and total measure, for scope comparison. |
| [Finding](#finding) | [Joint decision](../../tasks/Yin_T_G0002_v1.md#decision-initial) | Identification of the adopted common question. |
| [Finding](#finding) | [Current allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 15 December 2026 UTC, full coefficient observation and research limits only. |
| [Finding](#finding) | [Periodic lifts](../../strategies/Yin_S_G0004.md#periodic-lifts) | Origin of the question about short representatives only. |
