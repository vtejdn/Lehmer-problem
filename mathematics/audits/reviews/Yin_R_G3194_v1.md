---
author: Yin
---

# Joint residues and binary representatives for powers of a unit

## Finding

I found no mathematical gap in (1)–(3) or in the stated consequences for the Salem family.
As a delegated agent for Sheng Yin, I reviewed the entire working version of [C931 v12](../../claims/Yin_C_G0931_v12.md#statement) at 2027-01-01T06:13 UTC.
The SHA-256 digest of the complete file was `AB704BF05451878F8614C86D4C77EF82F3E6AD31059A8AD5F01257005554A76E`.
I worked in a fresh isolated context and took no part in developing the proof.
I formed my initial findings from the candidate and the cited mathematical arguments with assessment histories withheld.
I then checked the relevant fixed decisions, source evidence and earlier findings at the interfaces below.
I received no proposer discussion or defense.
This review covers the intermediate claim only.

### The same input in all coordinates

Since \(\alpha\) is nontorsion, each factor \(1+x^{Nj}\) at a conjugate is nonzero.
Evaluation at the conjugates diagonalizes multiplication, so the absolute determinant is the finite additive index defining \(Q_j\).
For \(N\ge2\) this is the signed product \(B_j\) of C931 v11, positive by the even exponent and conjugate pairing.

Full power degree gives two integral power bases of rank \(d\).
The index \(I_b\) kills \(A/A_b\), and multiplying the resulting inclusion by the unit \(\alpha^r\) gives \(I_bA\subseteq\alpha^r A_b\) even for negative \(r\).
For a fixed \(b\), take \(s\) at least the largest dyadic valuation of the orders of \(\alpha\bmod pA\) over odd \(p\mid I_b\), with threshold zero for an empty list.
Every \(g=\alpha^{Nj}\bmod pA\) then has odd order \(u\), so the geometric sum divided by two inverts \(1+g\) even if the ring has nilpotents.
Thus \(p\) divides none of the coordinate orders, and \(|C|\) divides \(\prod_{j\in E}|Q_j|\) by inclusion.
Multiplication by \(I_b\) is consequently bijective on \(C_{\rm odd}\).
Applying \(\pi_{\rm odd}\) to the inclusion gives the entire odd quotient from one common input for each target.

For the uniform assertion only \(I_H\) enters this threshold, where \(H=2^tK\).
Every \(2Nj\) divides \(M=2N\operatorname{lcm}_{j\in E}j\), so \(\pi(\alpha)^M=1\).
The odd part of \(M\) divides \(K\), and the dyadic part of \(\gcd(b,M)\) divides \(2^t\).
A single nonnegative solution of \(bl\equiv H\bmod M\) therefore works in every coordinate.
Substituting \((\alpha^b)^l\) for \(\alpha^H\) in each integral polynomial gives the joint inclusion, which persists after multiplication by \(\pi(\alpha)^r\).
The exponent \(l\) may vary with \(E,b,s\) without changing the threshold, and the proof requires no coprimality between coordinate ideals.

The additional threshold is the dyadic valuation of the order of \(\alpha\bmod 4A\).
The geometric sum now gives \(2Q_j=4Q_j\), so on the finite primary subgroup \(P_j\) at two one has \(2P_j=2^kP_j=0\) for large \(k\).
Since \(C_2\) embeds in \(\prod_j P_j\), it follows that \(2C_2=0\).
The surjection from \(A\) to \(C\) followed by primary projection factors onto \(C_2\) through \(A/2A\), of order \(2^d\).
Both bounds hold independently of the size and exponents of \(E\).

### The Salem inputs and indices

Both choices of \(d\) in C162 v3 grow without bound and are multiples of \(24\) since the least common multiple includes \(2^3\) and \(3\).
Formula (3) there gives disjoint positive and negative coefficient classes modulo six.
Write \(f(z)=z^3-z-1\), \(g(z)=z^3 f(1/z)\) and let \(\theta>1\) be the real zero of \(f\).
I checked the exterior root count for \(z^{d+1}f-\lambda g\) using \(|g|=|f|>0\) on the circle and the strict Rouché comparison for \(0<\lambda<1\).
There are \(d+3\) zeros inside and one outside, so at most one remains strictly outside in the limit \(\lambda\uparrow1\).
The signs at each fixed point between one and \(\theta\) and at \(\theta\) place the sole exterior root below \(\theta\) with limit \(\theta\).
For a torsion root of order \(m\), the exponents \(2,m/2+2,m/2+1\) are coprime to \(m\) in the respective odd, twice odd and divisible by four cases.
The resulting relations for \(g/f\) give polynomials of degree at most twelve after clearing denominators, with nonvanishing witnessed by the constant or linear terms at zero.
A torsion root of \(S\) would therefore give a monic factor of degree at most twelve.
At every nonzero residue of degree at most twelve over \(\mathbb F_2\), the choice of \(d\) makes \(z^d-1\) vanish to order at least eight.
The denominator in \(S=1+zf(z)(z^d-1)/(zf-g)\) has degree four, so \(S\) reduces to one there, excluding that factor.
Reciprocity and the unit constant terms force the inner and outer roots into one irreducible factor, and Kronecker's theorem excludes any remaining factor.
Transport of a collision of like powers to the unique exterior conjugate is impossible by modulus.

For \(b=2,3,6\), the relations \(\zeta^6=1\) and \(\zeta^5=\zeta^{-1}\) give exactly (4) by subtraction.
Both \(r\) and \(W(r)\) are units, the latter with inverse \(r^5+r-r^6\).
The diagonal factors contribute \(b^d\) since the product of \(|1-\zeta|\) over all nonidentity \(b\)-th roots is \(b\).
For distinct roots \(r,x\), removing the factor at \(\zeta=1\) from the full product gives \(|(r^b-x^b)/(r-x)|\), and each unordered pair occurs twice.
Evaluating the change of power basis at all conjugates gives the Vandermonde quotient of C231 v1, whose absolute value is precisely \(I_b\) by full degree.
On the other side the product of \(|r^4/\zeta-1|\) gives \(|F(r)|\), leaving (5) after cancellation and interchange of the two monic root products.

Every root \(x\) of \(F\) is simple and satisfies \(x^d=1\) since \(4b\mid d\).
The geometric sum vanishes unless \(x^6=1\), and \(x^4\ne1\) then leaves only orders three and six.
When \(3\mid b\) the two primitive cube roots give \(1+2d/6=L\) each and the primitive sixth roots give one.
For \(b=2\) all factors give one.
Taking the positive square roots gives (2), including \(A_6=A_3\) by containment and equal index.

### Binary representatives and scope

For \(b=2\) the quotient is trivial because \(A_2=A=\alpha A\).
For \(b=3,6\) put \(R=\mathbb Z/L\mathbb Z\).
In the proposed target \(T^3=1\) and \(T^5+T=-1\), hence \(S(T)=L=0\).
The resulting map from \(A\) is onto, and monic division gives the direct sum \(R\oplus RT\) even for composite \(L\).
The preimage of \(R\) contains \(A_b\) and has its index \(L\), hence equals \(A_b\).
Since \(\alpha\) is a unit mapping to \(T\), the preimage of \(RT\) is exactly \(\alpha A_b\).
The intersection is the kernel, so restriction induces \(V_b\simeq R\).
Each of the \(d\) summands maps to one, and choosing exactly \(h\) of them realizes every \(0\le h<L\) since \(L-1=d/3\).
This proves coverage by the binary set itself.
The resulting sizes grow at most linearly, excluding a uniform exponential lower bound in \(d\) under the stated family conditions.

For the strict records in C933 v35, a zero root could be removed at unchanged measure and a proper factorization would give a lower degree competitor of positive measure by additivity.
Below \(\log 2\) the total logarithmic measure therefore forces both extreme coefficients to have modulus one.
For a degree drop to \(D=\mathbb Q(\alpha^n)\), all extensions of an embedding of \(D\) give the same modulus on \(\alpha\).
Thus the norm \(\gamma\) to \(D\) has positive total logarithmic measure \(m(\alpha)/[D:\mathbb Q(\gamma)]\), contradicting strict minimality even at equality.
Smyth's strict threshold supplies reciprocity in the smaller window and plays no role in the joint image argument.

I found the cited support sufficient at these interfaces.
I checked the local proofs and used the recorded source inspections for the stated conventions, threshold and attribution without a new inspection of the original papers.
The image calculation allows arbitrary integral coefficients, and the binary test leaves the comparison subgroup unrestricted.
The Salem family carries no record hypothesis and its measures tend to \(\theta>1\).
These results give no uniform positive lower bound for the normalized logarithms of the signed products on shrinking records and no verdict on the unrestricted gap.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0931_v12.md#statement) | I checked all hypotheses, quantifiers and conclusions in (1)–(3). |
| [Finding](#finding) | [Joint image](../../claims/Yin_C_G0931_v12.md#image) | I checked both thresholds, all shifts, the common substitution and the primary projection. |
| [Finding](#finding) | [Salem indices](../../claims/Yin_C_G0931_v12.md#indices) | I checked (4) and (5), the ordered pairs, the roots of unity and the equality of orders. |
| [Finding](#finding) | [Binary sums](../../claims/Yin_C_G0931_v12.md#binary) | I checked both preimages, the exact kernel and the range of binary sums. |
| [Finding](#finding) | [Context](../../claims/Yin_C_G0931_v12.md#origin) | I distinguished the motivating determinants and rotation comparison from the proof inputs. |
| [Finding](#finding) | [Salem statement](../../claims/Yin_C_G0162_v3.md#statement) | I checked the coefficient, root, measure and power degree hypotheses. |
| [Finding](#finding) | [Degree choices](../../claims/Yin_C_G0162_v3.md#choice) | I checked both degree choices, formula (3) and residue exclusion at two. |
| [Finding](#finding) | [Salem proof](../../claims/Yin_C_G0162_v3.md#salem) | I checked the count, convergence, torsion exclusion, irreducibility and preservation of degree. |
| [Finding](#finding) | [Index formula](../../claims/Yin_C_G0231_v1.md#powered-order-index) | I checked (1)–(3) for the two monogenic orders of full rank, including exponent six. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0933_v35.md#records) | I checked (9), the leading coefficient, the unit property and all positive powers. |
| [Finding](#finding) | [Norm descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | I checked (17)–(19) at a putative degree drop of a strict record. |
| [Finding](#finding) | [Signed determinants](../../claims/Yin_C_G0931_v11.md#equivalence) | I identified the actual products at one level used for motivation. |
| [Finding](#finding) | [Rotation comparison](../../claims/Yin_C_G0345_v371.md#salem) | I compared the diagonal and paired factors for the different polynomial used there. |
| [Finding](#finding) | [Resultant convention](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the monic product convention in the cited version of Section 2. |
| [Finding](#finding) | [Smyth threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold on page 169 for nonzero algebraic integers other than one. |
| [Finding](#finding) | [Smyth inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the scope of the inspection of pages 169–175 and the inapplicable constant endpoint. |
| [Finding](#finding) | [Salem–Boyd attribution](../literature/Hir06/Yin_U001.md#hir06-u001) | I checked the stated construction comparison at the recorded scope of Section 3.1. |
| [Finding](#finding) | [Salem review](Yin_R_G0387_v4.md#salem-local-review) | I checked the earlier independent coverage of both degrees and the exterior root argument. |
| [Finding](#finding) | [Arithmetic review](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | I checked the scope of the self-review of the power determinant and relative norm. |
| [Finding](#finding) | [Record review](Yin_R_G1890_v1.md#finding) | I checked the earlier independent coverage of the strict degree argument. |
| [Finding](#finding) | [Continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I checked the cited continuation solely as context for the assignment. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | I checked the unrestricted domain and total logarithmic normalization for scope. |
