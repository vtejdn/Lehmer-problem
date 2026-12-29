---
author: Yin
---

# Three-term identities for Salem polynomials

On 29 December 2026 UTC in draft D161 I investigated the supply of identities in [S54](../strategies/Yin_S_G0054.md#scales) as a research delegate for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
For a Salem minimal polynomial \(R\), can one obtain a primitive identity \(A-B=RH\) of nonzero integer polynomials with \(m(A)+m(B)+m(H)\) tending to zero whenever \(m(R)\to0\)?
The special case where all three auxiliary measures vanish allows arbitrary cyclotomic products and monomials.
I use [total logarithmic Mahler measure](../audits/literature/Den09/Yin_U001.md#mahler-measure) with probability arclength and natural logarithms.
The [gap for triples](Yin_C_G0345_v1031.md#statement) would then exclude such a shrinking sequence.
Even a positive answer for all Salem polynomials would leave general reciprocal units open.

<a id="powers"></a>
## Positive and negative tests in the same Salem fields

For \(N\ge16\) use the positive exterior root \(\gamma_N\) of the [six-term family of C248](Yin_C_G0248_v1.md#statement).
It has the identity
\[
  z^N(z^3-z-1)+1-z^2-z^3
        =(1+z^{N+3})-z^2(1+z)(1+z^{N-2}).
\]
The complete left side is its Salem minimum times a cyclotomic product.
All factors on the right away from zero are cyclotomic by [binomial factorization](../audits/literature/Bel17/Yin_U001.md#bel17-u001).
Any common factors on the right can be cancelled.
This supplies the desired identity in unbounded degree with the auxiliary measures exactly zero.
The numbers tend to the plastic number, so their logarithmic measures stay away from zero.

For every fixed \(\kappa>0\) there is a threshold \(q_0(\kappa)\) with the following opposite property.
Let \(\gamma\) be any nontorsion algebraic unit of degree \(d\), take an integer \(q\ge\max(q_0(\kappa),d^{1+\kappa})\), and set \(\alpha=\gamma^q\).
Then **no** nonzero difference of signed products of monomials and cyclotomic polynomials vanishes at \(\alpha\).
Here the quotient left after division by the minimal polynomial can have arbitrary measure.
More precisely, if
\[
             \frac{a}{b}\alpha^u\prod_{j\in S}\Phi_j(\alpha)^{e_j}=1,
             \qquad a,b\in\mathbb Z\setminus\{0\},\quad u\in\mathbb Z,
\]
with \(S\) finite nonempty and every \(e_j\) a nonzero integer, then for \(J=\max S\) some rational prime \(p\mid ab\) satisfies \(p^d\ge qJ+1\).

Indeed the [primitive ideal estimate of C933 v2](Yin_C_G0933_v2.md#statement) gives a prime ideal of \(\mathbb Q(\gamma)\) at which \(\gamma\) has exact order \(qJ\), using the [accepted equal-field input](../audits/literature/Ope26u/Yin_U001.md#evidence) at its stated scope.
Its residue field has size \(p^f\) with \(f\le d\), and the order \(qJ\) divides \(p^f-1\).
The reduction of \(\alpha\) has order \(J\), so among the displayed factors only \(\Phi_J(\alpha)\) has positive valuation there.
This follows by factoring \(\alpha^J-1\) and excluding every proper divisor of \(J\), as in the [largest-index argument of C933 v3](Yin_C_G0933_v3.md#maximal).
Thus the scalar must have nonzero valuation there.
In particular no signed relation exists when \(S\ne\varnothing\).
When \(S\) is empty a signed relation implies \(u=0\) and sign \(+1\), hence identical products.

Use \(\gamma=\gamma_N\) above to obtain negative examples of unbounded degree.
Every positive power of a Salem number is Salem of the same degree.
Indeed the embeddings giving the same value of the power as the positive exterior embedding must send the original number to an exterior conjugate, of which there is only one.
The relative field degree is therefore one and powering preserves all root moduli relative to the unit circle.
Thus in these fields one generator admits the identity and every sufficiently high power fails even the divisibility test.
The obstruction concerns universal coverage of Salem numbers.
It gives no examples of small measure at those high powers, and does not exclude other small factors in the two products.
For bounded measure the [lower bound for distinct orders](Yin_C_G0933_v222.md#statement) still applies independently of the scalar.
The [whole-polynomial estimates for aligned products](Yin_C_G0345_v901.md#statement) cannot in general be applied to an individual divisor with uncontrolled complement.

<a id="example"></a>
## The remaining factor at index 630

A [relation of Bailey and Broadhurst](../audits/literature/BB99/readme.md#edition) does give divisibility for Lehmer's number.
For this specific relation the complement already costs more than \(\log(10/9)\) even after common factors are removed.
I checked the complement as main researcher when testing the scope of the draft.

Write \(Z_j=z^j-1\).
Clearing (1) on p. 2 of the cited manuscript gives the two products
\[
   A=z^{68}Z_{630}Z_{35}Z_{15}^2 Z_{14}^2 Z_5^6,\qquad
   B=Z_{315}Z_{210}Z_{126}^2 Z_{90} Z_3^3 Z_2^5 Z_1^3.
\]
Put \(R=z^{10}+z^9-z^7-z^6-z^5-z^4-z^3+z+1\), the [Lehmer polynomial](Yin_C_G0933_v16.md#arithmetic).
Here is a direct arithmetic check of divisibility.
Use \(u_0=1,\ u_1=z\), and recursively compute \(u_{2n}\) by squaring \(u_n\) and \(u_{2n+1}\) by multiplying \(u_{2n}\) by \(z\) for \(n\ge1\).
After every product replace \(z^{10}\) by \(z^{10}-R\) from the highest power down to reduce below degree ten.
With \(z^{68}\) replaced by \(u_{68}\) and each \(Z_j\) by \(u_j-1\), subtracting the two reduced products gives the ten coefficients
\[
                           (0,0,0,0,0,0,0,0,0,0).
\]
Thus \(R\mid A-B\).

At \(z=-9/10\) direct multiplication gives \(11/1000<A<12/1000\) and \(8/1000<B<9/1000\), while \(A(0)=0,\ B(0)=1\).
Thus \(A-B\) has a root in \((-9/10,0)\).
This is a root of neither product, and \(R\) cannot vanish there since for \(0<x<1\)
\[
 R(-x)=(1-x)(1-x^9)+x^3(1-x(1-x)-x^3(1-x))>0 .
\]
Indeed \(x(1-x)\le1/4\).
The common gcd of \(A,B\) is cyclotomic by factorization, so it is coprime to \(R\).
After dividing out this gcd and \(R\), the nonzero integer constant of the quotient and the surviving root give the asserted bound by Jensen's formula.

<a id="interlacing"></a>
## The rational linear combinations of a single type IV pair

Suppose \(\tau_i\to1\) through Salem numbers, and for each choose any representation of [McKee and Smyth, Theorem 7.3](../audits/literature/MS12b/Yin_U002.md#ms12b-u002).
Eventually every such representation has [type IV](Yin_C_G0901_v575.md#statement).
Suppress the sequence index and put
\[
        L=(z+1)Q/(z-1),\qquad F=2P-L,\qquad E=P-F=L-P,\qquad r=r_P.
\]
Here \(Q\) is antireciprocal and \(P\) reciprocal, as in the [orientation and ordering theorem](Yin_C_G0904_v189.md#statement).
Both \(P,L\) are monic integral of the same degree and constant one.
The [factorization](Yin_C_G0914_v4.md#core-moments) gives \(F=R C_F\) for the Salem minimum \(R\) and a monic cyclotomic product \(C_F\), since the complete cleared polynomial there is \((z-1)F\).
In particular \(F\) is monic with constant one and \(m(F)=\log\tau\).
Both input radii [tend to infinity](Yin_C_G0147_v200.md#radii), so omitting the weight \(2\) in the cost still leaves two unbounded measures.

In fact the line \(\mathbb Q F\) is the only direction in \(\mathbb Q P+\mathbb Q L\) whose primitive integral representative can have bounded measure along the sequence.
The minimum of the logarithmic measures over all other directions tends to infinity.
This remains true after removing arbitrary monomial and cyclotomic factors.

To prove this, use the [normalized disk factorization of C914 v8](Yin_C_G0914_v8.md#outer).
In its notation
\[
              \frac P F=(1-z)\frac{I_r O_P}{I_\tau},
     \qquad I_t(z)=\frac{1-tz}{1-z/t}.
\]
On each fixed compact subdisk \(O_P\) and its inverse are uniformly bounded and \(O_P(0)=1\).
The same holds eventually for \(I_\tau\) and its inverse.
Consequently
\[
                   [z]E=-r+O(1),\qquad
                   E/F=(-r+O(1))z+O(r|z|^2)
\]
uniformly on \(|z|\le1/4\), by the Taylor estimates on a larger disk.
Write \(g\) for the positive content of \(E\) and \(E_0=E/g\).

We claim \(r/g\to\infty\).
Otherwise take a subsequence with \(r/g\) bounded.
The [centered logarithm bound](Yin_C_G0914_v7.md#input-tail) gives
\[
   \left\|\log|P/F|-\log r+\log\tau\right\|_2=O(1),
\]
where division by \(z-1\) in our definition of \(F\) costs only a bounded \(L^2\) norm.
Thus for probability arclength \(\nu\),
\[
 h(F,E_0)=m(F)+\int\log^+|E_0/F|\,d\nu
       \le m(F)+\log 2+\int\log^+|P/(gF)|\,d\nu=O(1).
\]
Common irreducible factors of \(F\) and \(E_0\) also divide \(P\), hence are cyclotomic by the exterior-root ordering.
Both polynomials are primitive.
The [removal result of C147 v200](Yin_C_G0147_v200.md#removal) uses monic nontorsion parts, whereas \(E_0\) might have nonunit leading coefficient.
Instead apply the [pair estimate](Yin_C_G0147_v199.md#height) directly and then [common-factor descent](Yin_C_G0147_v154.md#descent) to the resulting bounded-length integral presentation of \(F/E_0\).
The numerator after descent has precisely the nontorsion roots of \(R\) with their multiplicities.
After division by its leading coefficient and removal of any monomial this gives a monic cyclotomic multiple of \(R\) of bounded length, by monicity of \(R\) and the cyclotomic factors.
This contradicts the [fixed-support gap](../audits/literature/DS17/Yin_U001.md#ds17-u001) since \(m(R)\to0\) through positive values.

Now every integral member is \(aF+bE_0\) with integers \(a,b\), since \(a\) is its constant term and \(E_0\) is primitive.
Take \(b\ne0\).
For \(a=0\) its measure is at least \(\log|b[z]E_0|\) by [Jensen's formula](../audits/literature/Hay59/Yin_U001.md#hay59-u001), hence diverges.
For \(a\ne0\) a bounded subsequence of measures would force \(|a|\) bounded by the same formula.
At the real point \(x=-2ag/(b[z]E)=o(1)\), the linear term in \(bE_0/F\) is \(-2a\) and its nonlinear remainder is \(o(|a|)\).
The denominator has no zero between zero and \(x\) by the factorization of \(F\).
The values of \(a+bE_0/F\) at the two ends of this interval have opposite signs.
Hence this function has a zero in the interval.
This zero of \(aF+bE_0\) contradicts bounded measure by Jensen's formula again.
This proves the assertion for all rational directions.

<a id="sources"></a>
## What the coverage statements provide

On 29 December 2026 UTC I checked the following primary passages for the supply question against the indicated local inspections.
The checks concern the statements and their applicability, without independent review of the classifications or of the numerical searches.

* In [McKee and Smyth, arXiv:1008.0731, pp. 16–17](https://arxiv.org/pdf/1008.0731#page=16), Theorem 7.1 gives \(S_\epsilon R=zA+\epsilon A^*\) with a Pisot polynomial \(A\), as in [MS12b-U001](../audits/literature/MS12b/Yin_U001.md#ms12b-u001).
Each input costs at least the logarithm of the plastic number by the [Pisot lower bound used in the ordering argument](Yin_C_G0904_v189.md#pisot).
Theorem 7.3 gives the four types and the equation \(2(z-1)P=(z+1)Q\) at the Salem root.
It does not restrict the inputs to cyclotomic products.
Theorem 9.2 on p. 18 assumes the existence of a smallest Salem number.
* For integer symmetric matrices, [McKee and Smyth, arXiv:0907.0371, Corollary 2, p. 3](https://arxiv.org/pdf/0907.0371#page=3) gives a gap for the complete reciprocal polynomial.
An additional exterior factor in a trace realization prevents transferring this bound to a designated Salem factor.
The [explicit excluded measure on p. 5](../audits/literature/MS12/Yin_U001.md#ms12-u001) already rules out exact preservation in general.
* Searching for cyclotomic relations and polylogarithm ladders led to [Bailey and Broadhurst, author manuscript of 12 October 1999](https://www.davidhbailey.com/dhbpapers/ladder.pdf).
Their [equation (1) on p. 2](../audits/literature/BB99/readme.md#edition) gives a relation of index 630 for Lehmer's number.
Equations (10)–(12) on pp. 3–4 concern a multiplicative relation at the number and a necessary test using norms.
Clearing denominators of the rational exponents gives divisibility by the minimal polynomial without specifying the remaining factor.
The family in (37)–(38) on p. 10 uses the polynomial \(z^3-z-1\) with the opposite sign of the reciprocal term from the first example above.
These passages give no universal existence statement or small-measure bound on the quotient.
The [degree-free count of C147 v321](Yin_C_G0147_v321.md#records) likewise leaves a single prescribed factor open.
No assertion about the absence of other constructions follows from this bounded search.

## Assessment history

### Decision supply

| Field | Value |
| --- | --- |
| date | 2026-12-29T09:06 |
| status | proved |
| reason | I accept the tests at the stated scopes. The last index supplies a primitive ideal for the large powers, the index 630 identity retains another interior root and the content estimate gives uniform escape of every other direction for the interlacing pair. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Power tests](#powers) | The power and interlacing tests including the fixed example and the stated scope of the coverage comparison. Opening question, triple implication, every N at least 16, uniform scalar obstruction and preservation of degree. |
| argument | [Index 630](#example) | Clearing, both exact divisibility checks, rational signs, common factors and the strict measure bound. |
| argument | [Rational directions](#interlacing) | Every chosen representation and all varying rational directions, including content, descent, minimum and removals. |
| argument | [Coverage](#sources) | All three source comparisons, the single-factor limitation and the stated search boundary. |
| dependency | [Mahler convention](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Total natural logarithmic measure on the probability circle. |
| dependency | [Salem family](Yin_C_G0248_v1.md#statement) | Complete polynomial, Salem factor, unbounded degree and limiting root. |
| dependency | [Binomial factors](../audits/literature/Bel17/Yin_U001.md#bel17-u001) | Monicity, integrality, irreducibility and the full divisor factorization. |
| dependency | [Primitive ideals](Yin_C_G0933_v2.md#statement) | Uniform positive simple weight for the original unit at order qJ. |
| dependency | [External acceptance](../audits/literature/Ope26u/Yin_U001.md#evidence) | Scope and verification limits of the input to C933 v2. |
| dependency | [Largest order](Yin_C_G0933_v3.md#maximal) | Exclusion of smaller indices, including arbitrary exponent signs. |
| support | [Bailey and Broadhurst](../audits/literature/BB99/readme.md#edition) | Author manuscript, equations (1)–(2), (10)–(12) and (37)–(38), including the reciprocal sign. |
| dependency | [Lehmer polynomial](Yin_C_G0933_v16.md#arithmetic) | Degree-ten minimum and unique positive exterior root. |
| dependency | [Interlacing theorem](../audits/literature/MS12b/Yin_U002.md#ms12b-u002) | Theorems 7.3 and 9.2, monicity, type 2 SS conditions and smallest-number hypothesis. |
| dependency | [Type restriction](Yin_C_G0901_v575.md#statement) | Uniform exclusion of types I–III for every sufficiently small output. |
| dependency | [Orientation](Yin_C_G0904_v189.md#statement) | Reciprocity signs and strict order of the exterior roots. |
| dependency | [Pisot bound](Yin_C_G0904_v189.md#pisot) | Nonreciprocal, reciprocal and integer cases of the plastic-number lower bound. |
| dependency | [Complete factorization](Yin_C_G0914_v4.md#core-moments) | Sole simple exterior root of the cleared polynomial and its cyclotomic remainder. |
| dependency | [Escaping radii](Yin_C_G0147_v200.md#radii) | Both monic input radii diverge on every such sequence. |
| dependency | [Disk factors](Yin_C_G0914_v8.md#outer) | Normalization, sign, bounded outer factor and inverse on compact subdisks. |
| dependency | [Centered logarithms](Yin_C_G0914_v7.md#input-tail) | Absolute square-integrable comparison for complete polynomials before the crossing tests. |
| dependency | [Pair estimate](Yin_C_G0147_v199.md#height) | Bounded integral presentations for arbitrary nonzero integral pairs of bounded height. |
| dependency | [Common-factor descent](Yin_C_G0147_v154.md#descent) | Through the bounded integral residuals without common nonzero nontorsion roots. |
| dependency | [Fixed-support gap](../audits/literature/DS17/Yin_U001.md#ds17-u001) | Theorem 2 for the nonzero integral multiple with uniformly bounded support. |
| dependency | [Jensen's formula](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Center nonzero after monomial removal, including boundary zeros and multiplicity. |
| review | [R2621](../audits/reviews/Yin_R_G2621_v1.md#finding) | Isolated independent review including the arithmetic at index 630, the primitive ideal input, the uniform type IV conclusion and the source comparison. |

## Current assessment

[Selected decision](#decision-supply)
