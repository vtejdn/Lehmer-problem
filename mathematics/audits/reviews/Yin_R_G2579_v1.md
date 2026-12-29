---
author: Yin
---

# Independent review of the common factor degree and the Taylor coefficient bounds

<a id="finding"></a>
## Finding on the full argument

At 2026-12-29T04:32 UTC I found [C965 v6](../../claims/Yin_C_G0965_v6.md#statement) valid at its stated scope, including (1)–(7), the examples and the comparisons.
I reviewed the text before assessment with SHA-256 `D4E50A8258B0CBF0B1374558E735E25C74BE633D482E294460DEAE5A850B9EA8` as an isolated Codex agent for Sheng Yin, the human record author.
I took no part in developing the proof.
I formed and reported my initial findings from the candidate and the necessary mathematical passages before consulting the input decisions, earlier findings and further source evidence.
I received no prior verdict on the candidate, development discussion or author defense.

### Factorization over the common ring

The condition \(O'\ne\pm O\) makes \(X,Y\) and \(Z\) nonzero, even if one of \(O,O'\) vanishes.
The equation \(SZ=\lambda XY\) gives \(\deg Z=g-r-s\), hence \(r+s\le g\), with \(r,s\) positive odd by parity.
Removing the common primitive part \(A\) leaves coprime \(C,D\), so \(C\) divides \(Y\) over \(\mathbb Q\) and \(Z\) is a scalar times \(BD\).
Reduction at every prime proves primitivity of all products and integrality of the scalars.
A common root of \(A,B\) would also be a common root of \(E,O\), proving the extra assertion under the coprimality hypothesis.
Uniqueness of the monic gcd after reflection fixes the parity of \(A\), and the quotients then give the other three parities.
The two degree drops are exactly \(\deg A-\deg B\) and \(\deg C-\deg D\).

Before division by two the scalar parities agree within each of the pairs \((w,v)\) and \((x,y)\), since the paired products coincide modulo two and primitive products remain nonzero there.
Four odd scalars would give odd \(a,b\), hence \(T^2=U^2\) in \(\mathbb F_2[t]\).
Injectivity of squaring and separation by parity would then make all four scalars even.
In the case of four even scalars, division gives \(w=1\) and \(M=4\lvert wv+xy\rvert\) in the new variables.
Otherwise \(M=\lvert wv+xy\rvert\) is odd and \(w\) divides two.
Thus \(Lw\) is invertible in both cases and \(\Delta=\lvert wv+xy\rvert\) is a positive multiple of \(a+b\) by coprimality.
The two leading coefficients multiply to that unit \(Lw\) and the sign of \(B\) reverses under the normalized reflection of degree \(\deg A\).
This gives one monic pair of degrees \(\deg A,\deg C\) over the entire ring, retained under every indicated reduction, even for repeated factors or coincident traces.
Over a residue field the irreducible \(T_0\) divides one of the factors, leaving degree at most \(h\) for the other, also when the multiplier has cyclotomic lift.

With \(u=\operatorname{lc}(O^2-O'^2)/b\) as in C965 v2, the first change of the squared-root polynomials has index \(j=(r+s)/2\) and coefficient \((a+b)u=\operatorname{lc}(R)\) with the output taken first.
The two measures double, giving (2) since \(M\) divides that coefficient.
For the cubic example \(X=4t^2,\ Y=2(t^2+1)\), so \(R=12t^2(t^2+1)\).
The reductions modulo three give the displayed pair with first factor \(t+1\), whereas the cubic takes value one at both elements modulo two.
This excludes any proper monic splitting modulo twelve or six.

### The relation and its coefficient estimates

The common lift of exponent \(g\) embeds the trace coefficient space, and two independent rational coefficient vectors remain independent over \(\mathbb C\).
At zero only \(e^2\) among \(e^2,o^2,h^2\) is nonzero, and proportional squares of \(o,h\) would give proportional polynomials.
A dependence of \(eo,fh\) would give a nonzero constant \(\rho=(fh/eo)^2\).
If \(\rho=1\), comparing sum and product forces \(f^2=e^2\) or \(f^2=\lambda o^2\).
The first forces proportional odd parts and the second fails at zero.
For \(\rho\ne1\) the quadratic in \(X^2\) has discriminant \(16\lambda^2\rho(\rho-1)\) and nonzero constant term.
After dividing the square identity by \(o^4\) and multiplying by \(D^4\), the four coprime fibers \(N-\xi D\) have a square product.
Each has degree \(n>\deg D\), and a zero of multiplicity \(k\) has \(D\ne0\) there and contributes \(k-1\ge k/2\) to \(N'D-ND'\).
This gives at least \(2n\) zeros counted with multiplicity in a polynomial of degree at most \(2n-2\), which is nonzero because the rational function is nonconstant in characteristic zero.
Thus the six products span dimension five, with the displayed relation supported on four terms at \(\lambda=1\) and six otherwise.
No restriction on common zeros of \(q,v\) enters this count.

The coefficient of \(q^2\) relative to \(p^2\) in (4) makes the first-column exchange preserve the determinant exactly.
Off the finite zero sets the smaller choice subtracts \(2\log^+\lvert P/Q\rvert\) from the sum of column logarithms.
Each normalized derivative maximum is at least one, so we may include all columns of both lists in the upper bound.
Their logarithms have bounded total integral by (6) of C345 v902 with mass one, \(D=2d\) and \(k\le5\).
Rotation preserves measure, and the sums of column measures are \(4m(P)+2m(Q)\) and \(6m(P)+4m(Q)\), respectively.
The difference of the two opposite positive-log integrals is \(m(P)-m(Q)\).
Here \(P\) is primitive irreducible with constant term one and \(0<\mu\le1\), and the distinct monic \(Q\) of equal degree avoids \(P\).
Thus (4) of C147 v290 gives (6) with absolute constants even for reducible \(Q\) of measure at most one.

In the three-column case the first two columns give a determinant of modulus four on \(e^2+o^2,eo\), and the last contributes \(-2\) on \(fh\).
For five columns the first three give modulus eight on \(e^2,o^2,eo\), and the last two give modulus \(2(1+\lambda)\) on \(h^2,fh\).
Removing the constant row and its pivot leaves the stated parity blocks, with nonzero integral minors and disjoint index sets.
Expanding the Euler determinant directly gives the minor times the Vandermonde product at each increasing tuple.
The prefix ranks bound every coordinate below by the corresponding first rank increase, so only the pivot tuple contributes at the least sum.
Consequently \(W\ne0\), and removing its initial power of \(z\) gives the claimed lower bound by the circle formula.
Together these checks give (5) with \(m_0=3,10\), respectively.
Every factor in \(V(I)\) is at least the smallest consecutive gap, and \(\mu^{c/3}\le\mu^{c/10}\) in this range.

### Examples, inputs and limits

For \(\alpha<\beta\) the first minors are triangular up to a swap, and \(2\alpha\ne\beta\) follows from oddness.
Multiplication of the ten differences gives eight times the displayed product of order factors.
If \(r<s\) after a possible reflection, \(2o=(o-h)+(o+h)\) has order \(r\) and \(H=o+h\) has order \(s\).
Division by \(f+e\) gives order \(r+s\) for \(f-e\), so the changes \(fh+eo\) and \(h^2-o^2\) start with \(H\) and \(-2oH\), respectively.
This gives both stated minors and \(\lvert\operatorname{lc}(R)\rvert=2(1+\lambda)b_0b_1\).
For \(\lambda=1\) it yields (7), with \(rs(s-r)\ge\epsilon^2s^3\) in the indicated range.
When the initial orders coincide, the rank proof still gives finite pivot indices.

For each of \(P(z)/Q(z)\) and \(P(z)/Q(-z)\), the denominator has constant term one, is monic of degree \(d\) and differs from \(P\).
Irreducibility and positive measure leave a nontorsion zero, and the integral germs first differ from one at \(r,s\) since the even difference starts at \(r+s\).
In C917 v96 take \(X=Y=1\), any auxiliary orders tending to infinity and weights \(1,-1\).
The powering condition is empty, the unweighted measure sum tends to zero and the weighted degree is \(2d\).
This proves the cited \(o(d)\) comparison independently of the power saving in (5).
In the single-minor example of L486 the pivot tuple \(0,1,2,m\) gives a Vandermonde product of order \(m^3\), whereas the four leading degrees give order \(m^6\), accounting for the stated clustering loss.

I checked the selected input decisions and the relevant independent findings for [the record setting](Yin_R_G2574_v1.md#finding), [the coefficient bound](Yin_R_G2575_v1.md#finding), [cyclotomic multipliers](Yin_R_G2576_v1.md#finding), [logarithmic derivatives](Yin_R_G1493_v1.md#finding), [arbitrary partners](Yin_R_G2519_v1.md#finding) and [Taylor contact](Yin_R_G1649_v1.md#finding).
I found the source evidence adequate for these uses.
I accepted the recorded inspections of Den09 and Hay59 for total logarithmic measure and the circle formula including boundary zeros.
I did not re-audit the original sources or the full upstream proof chains.
The ledger supplies a calculation and comparison only.
This review covers the intermediate claim and leaves open the existence of the stated changes on shrinking records and the unrestricted Lehmer problem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0965_v6.md#question) | Nontrivial input, squared-root comparison and purpose of the height test. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0965_v6.md#statement) | All quantifiers, (1)–(2), the common degree and the irreducible-factor consequence. |
| [Finding](#finding) | [Factorization](../../claims/Yin_C_G0965_v6.md#factorization) | Primitive products, parity, (3), divisibility, units and simultaneous normalization over the whole ring. |
| [Finding](#finding) | [Boundary](../../claims/Yin_C_G0965_v6.md#boundary) | Cubic identity, content, independence and both reductions. |
| [Finding](#finding) | [Rank](../../claims/Yin_C_G0965_v6.md#rank) | Independence of the two parity blocks, all values of the squared ratio and uniqueness in (4). |
| [Finding](#finding) | [Scales](../../claims/Yin_C_G0965_v6.md#scales) | Hypotheses, constants, both determinants, integrated estimates, pivot minors and the gap in (5)–(6). |
| [Finding](#finding) | [Examples](../../claims/Yin_C_G0965_v6.md#examples) | Both specializations, (7), coincident orders, the conditional sequence and limits of the comparison. |
| [Finding](#finding) | [Record setting](../../claims/Yin_C_G0965_v1.md#exchange) | The strict record input, trace parity and rotation of the lift. |
| [Finding](#finding) | [Strict minima](../../claims/Yin_C_G0933_v35.md#records) | Irreducibility by descent in degree for the small strict record comparison. |
| [Finding](#finding) | [Weight setting](../../claims/Yin_C_G0965_v2.md#statement) | Monic integral traces, positive real weight and (2) for the first coefficient change. |
| [Finding](#finding) | [Weight bound](../../claims/Yin_C_G0965_v2.md#height) | Squared roots, sign, first differing index and doubling of total measures. |
| [Finding](#finding) | [Coefficient estimate](../../claims/Yin_C_G0345_v624.md#coefficient) | Equation (4) for monic degree \(d\) polynomials with multiplicities. |
| [Finding](#finding) | [Cyclotomic multiplier](../../claims/Yin_C_G0965_v3.md#question) | Monic product and the trace degree of the auxiliary factor. |
| [Finding](#finding) | [Squared-root congruence](../../claims/Yin_C_G0965_v3.md#degree) | The congruence at primes dividing \(a+b\) and its compatibility with equal reductions. |
| [Finding](#finding) | [Total measure](../literature/Den09/Yin_U001.md#mahler-measure) | Probability arclength, integrability, monomial invariance and root formula. |
| [Finding](#finding) | [Centered formula](../literature/Hay59/Yin_U001.md#hay59-u001) | Jensen's lower bound after removing the initial monomial, including boundary zeros. |
| [Finding](#finding) | [Arbitrary partners](../../claims/Yin_C_G0147_v290.md#partners) | Equation (4), absence of cancellation, absolute constants and direction of the quotient. |
| [Finding](#finding) | [Derivative estimate](../../claims/Yin_C_G0345_v902.md#derivatives) | Equation (6) on the full circle for both lists with degree bound \(2d\). |
| [Finding](#finding) | [Euler expansion](../../ledger/Yin_L_G0486_v1.md#minor) | Direct verification of the expansion for the unnormalized polynomial determinant and the least index sum. |
| [Finding](#finding) | [Clustering](../../ledger/Yin_L_G0486_v1.md#clustering) | Single-minor example and the two powers of the degree parameter in the comparison. |
| [Finding](#finding) | [Taylor contact](../../claims/Yin_C_G0917_v96.md#statement) | Both integral germs, weights, unweighted measure sum and surviving residue. |
| [Finding](#finding) | [Weighted degree](../../claims/Yin_C_G0917_v96.md#costs) | Equation (3) at the first discrepancy with \(X=Y=1\) and \(V=2d\). |
