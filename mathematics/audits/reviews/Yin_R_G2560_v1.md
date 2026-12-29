---
author: Yin
---

# Independent review of the reciprocal factor selected by trace zero

<a id="finding"></a>
## The local factor and the conditional measure bounds hold

At 2026-12-29T02:41 UTC I found the full [statement of C964 v1](../../claims/Yin_C_G0964_v1.md#statement), its proof and the comparison (6) valid.
I reviewed the working revision before any assessment, with SHA-256 `E5F2FDCB03B513D879106142414EF84CB53DBDB9C9E4764A9706A761DA4FAC92`.
I was a separate reviewing agent for Yin and took no part in developing the proof.
I formed and reported my first findings from the fixed text, the mathematical passages it cites and the common question before reading earlier assessments, reviews or source inspections.
I received no proof development discussion, author defenses or prior verdict on this claim.

### The selection, lift and period

The trace polynomial is separable of degree \(q^{k-1}\), and its roots satisfy \(Y^{q^k}=Y\).
Even \(k\) puts both excluded points in the kernel.
The map on the remaining points is injective, commutes with squaring and sends translation by one to inversion.
Thus \(Q_0\) is defined over \(\mathbb F_2\) and has \(d\) distinct nonzero roots in inverse pairs, all different from \(1\).
In (4) only the first term has degree \(d+1\), and the \(d\) selected zeros together with zero determine the monic polynomial.

Since \(N+qs=D\) and \(4qs<D\), the two summands of \(F\) are reversals in degree \(D\) with leading and constant coefficients one at the respective ends.
The odd exponent \(D\) gives simple roots modulo two.
The correction map at each precision is bijective by invertibility of \(H_0\) modulo \(Q_0\) and the degree bound on the error.
The cross term vanishes since \(2i\ge i+1\).
Every monic lift has the prescribed degree and complement reduction, so uniqueness of the compatible pair gives uniqueness of the factor.
The constants multiply to one, and normalized reversal preserves both reductions.
Evaluating the resulting identity for \(Q\) at one forces \(Q(0)=1\) since \(Q_0(1)\ne0\).

The kernel contains \(K=\mathbb F_h\) and is larger since \(k-1>k/2\).
The selected elements generate a subgroup containing \(K^\times\).
For a kernel element \(y\) outside \(K\), both \(y+z\) and \(y+z+1\) are nonzero for every \(z\in K\).
If two distinct parameters give the same coset, the quotient formula forces \((y+z)(y+t+1)\in K\).
Its coefficient of \(y\) in the quadratic extension is \(y+y^h+z+t+1\), so there is at most one other parameter in each fiber.
The image subgroup has at least \(h/2\) elements, exceeding \((h+1)/3\) even at \(h=4\).
The odd order \(h+1\) therefore forces surjectivity.
An exponent killing \(S\) kills all \(D\) nonzero elements, and the degree bound for \(X^L-1\) proves minimality without requiring a primitive element in \(S\).

### Consequences of descent

Monic division over \(\mathbb Q\) leaves zero remainder by the given factorization over \(\mathbb Q_2\).
Both rational factors are then integral.
Oddness of \(Q(\pm1)\) gives the unit test at one and forces \(H(-1)=0\).
At minus one the derivative contributions after removing \((-1)^b\) are \(N,-qs,-2qs\), summing to \(D-4qs>0\).

For (5), divisibility of the full reduction gives \(\alpha^L=1+2w\) in \(\mathbb Z[\alpha]\).
Squaring gives \(4(w+w^2)\) after subtracting one.
When this difference is nonzero, its absolute norm is at least \(4^e\), whereas multiplying the conjugate bounds gives at most \(2^e\exp(2Lm(P))\).
This proves (5) and forces \(\zeta^D=\pm1\) for torsion roots of \(F\).
For each fixed sign, equal \(q\)-th powers imply equal roots since their ratio has order dividing both \(q\) and \(D\).
The term \(u^sB(u)\) has degree \(2s>s\), so the two signs account for at most \(4s\) roots in total.
Squarefreeness follows from monicity and simple reduction, and the remaining irreducible factors of the descended \(Q\) contribute at least \((d-4s)\log(2)/(2D)>0\).

The zeros of \(A\) and \(B\) have moduli on opposite sides of one, so multiplication by \(A(X^q)\) on the quotient by any monic integral divisor \(R\) has nonzero integer determinant.
The defining equation of \(F\) and the triangle inequality bound the absolute determinant times \(\exp(Nm(R))\) by \(3^{b\deg R}\exp(qs\,m(R))\).
This works for reducible \(R\) and roots on the circle.
The strict estimates \(D-2qs>D/2\) and \(qd<D\) give the final upper bound.
For \(r\ge2\), \(q\ge4\) gives \(2q(q+1)<q^3-2\), and \(k=q^2,\ b=\lfloor q/r\rfloor\) meet all restrictions.
If descent holds for unbounded \(r\), one can choose increasing indices with upper bound \(2(\log 3)/r\) tending to zero.
More generally \(q\to\infty\) and \(b=o(q)\) suffice along admissible descents.
This review establishes no such descent and makes no Task completion finding.

### Comparison and source coverage

For (6), the squarefree reduction and nested orders make the largest residue order \(L=3^j\) a period of the full factor.
For \(j>0\), the binomial expansion gives \(v_3(x^3-1)=1+v_3(x-1)\) for integers \(x>1\) congruent to one modulo three.
An exponent prime to three preserves it.
Starting at \(4\) gives squaring orbit length \(2\cdot3^{j-1}\), so (5) yields \((\log 2)/3\).
For \(L=1\), including \(n=0\), degree at least one suffices.
With the trace selection the analogous common-period ratio \(d/D<1/q\) gives no uniform obstruction by this estimate alone.

The cited source evidence suffices for the uses checked.
I used Smy08 for the root product with natural logarithms and Con26d, Theorem 2.1, for monic rational factors of a monic integer polynomial.
The questioned resultant assertion elsewhere in Smy08 and the Eisenstein criterion in Con26d play no role.
I reused the recorded source inspections without reopening the originals.
The lifting and norm calculations are complete locally, and I checked their adaptations directly.
The earlier height estimate motivates the degree comparison only.
I checked the related prior findings at these interfaces without extending their coverage to this construction or reauditing the earlier families.
I did not inspect drafts or verify the development history.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Motivation](../../claims/Yin_C_G0964_v1.md#origin) | Degree fraction and distinction between local lifting and integral descent. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0964_v1.md#statement) | All positive \(r,k,b\) with even \(k\ge4\) and \(4s<d\), (1)–(3), both limiting implications and the explicit sequence. |
| [Finding](#finding) | [Lift](../../claims/Yin_C_G0964_v1.md#lift) | Trace kernel, (4), inverse pairs, simple reduction, unique compatible lifts and constant one. |
| [Finding](#finding) | [Period](../../claims/Yin_C_G0964_v1.md#period) | Quadratic extension \(E/K\), collision bound, generation and minimal positive exponent. |
| [Finding](#finding) | [Integrality](../../claims/Yin_C_G0964_v1.md#integers) | Rationality assumption, both monic factors, endpoint values and derivative. |
| [Finding](#finding) | [Torsion](../../claims/Yin_C_G0964_v1.md#torsion) | General norm inequality (5), both signs, injectivity, multiplicities and lower bound. |
| [Finding](#finding) | [Upper estimate](../../claims/Yin_C_G0964_v1.md#upper) | Every positive-degree monic integral divisor, determinant, total measure and strict final inequality. |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_G0964_v1.md#comparison) | Every \(n\ge0\), full reduction, squaring orbits, (6) and scope of the common-period test. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | Total measure and the implication of an admissible sequence of descents. |
| [Finding](#finding) | [Moving curves](../../claims/Yin_C_G0345_v929.md#statement) | Motivation from relative degrees in (4) only. |
| [Finding](#finding) | [Coprime lifting](../../claims/Yin_C_G0345_v216.md#lifts) | Degree-bounded corrections and normalized reversal at two. |
| [Finding](#finding) | [Period norm](../../claims/Yin_C_G0345_v874.md#norm) | Squaring a congruence modulo two and taking norms given full divisibility. |
| [Finding](#finding) | [Prime powers](../../claims/Yin_C_G0345_v874.md#binary) | Order of two modulo powers of three and the residue degree bound. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Recorded root product and total logarithmic measure in (1)–(2), pp. 322–323. |
| [Finding](#finding) | [Con26d](../literature/Con26d/Yin_U001.md#con26d-u001) | Recorded Theorem 2.1, pp. 2–3, for both monic rational factors. |
| [Finding](#finding) | [Height review](Yin_R_G1808_v1.md#finding) | Scope of the earlier comparison and identification of the root product in Smy08. |
| [Finding](#finding) | [Lifting review](Yin_R_G0562_v216.md#simultaneous-lifts) | Coprime lifting, Hensel attribution and reversal only. |
| [Finding](#finding) | [Period review](Yin_R_G0562_v1022.md#finding) | Full reduction, characteristic-two norm and odd prime-power order calculation. |
