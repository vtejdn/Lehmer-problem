---
author: Yin
---

# Independent review of coefficient content and root heights at roots of unity

<a id="finding"></a>
## The two loss bounds and the integer content formula

At 2026-12-29T11:08 UTC I independently checked the full statement and proof of [the estimate](../../claims/Yin_C_G0975_v2.md#orbit) for Yin.
The copy before assessment had SHA-256 `D8FA4B8B4DE5E2E84B61FED1A1ABDA995152F3195C8BB662F9E42662A78986F7`.
I worked in a separate context and took no part in developing the proof.
I formed and reported my first findings from the claim and the two cited mathematical passages before consulting any assessments.
I then checked the source record and the normalization of the earlier valuation argument.
I found no gap in (1)–(4) or their stated consequences.

### The orbit and the height identity

For linearly independent \(A,B\) over any number field \(K\), a nonzero coefficient minor rules out a zero factor even after scalar extension.
The field \(K(\zeta)\) contains all \(n\)-th roots of unity, so fixing one extension of an embedding of \(K\) sends the orbit onto precisely the indicated conjugates.
The tower through \(\mathbb Q(\zeta)\) gives \(DN\ge\varphi(n)\) for every \(n\ge3\).
In a splitting field, reduction after scaling to unit norm gives Gauss multiplicativity, including for nonintegral coefficients.
The leading coefficient contributes zero in the combined average by the product formula.
Indeed the product of its absolute values over all embeddings is the absolute value of its rational norm, whose prime valuations account for the finite terms with weights \(n_v\).
Grouping extensions of a place preserves the average because their relative local degrees sum to the extension degree.
Each complex pair counts twice and a zero root contributes zero.
This proves (2) with multiplicities and allows repetitions between conjugate factors, which have the same sum of heights.
Degree loss forces \(b_d\ne0\) and a conjugate of \(\zeta\) over \(K\) to equal \(a_d/b_d\in K\), hence \(N=1\).
The added projective point at infinity has height zero, and the example over \(\mathbb Q(i)\) indeed gives the constant one.

### Local estimates and summation

The minor identity bounds each loss by \(\delta_v\), even if \(M_v<1\).
A positive maximum forces both coefficient norms to be \(M_v\).
Subtracting its factor from any other gives the distance bound in the claim.
All omitted distances to other \(n\)-th roots are at most one, so the derivative gives the upper bound \(-\log|n|_v\) on the sum excluding the maximum.
This covers \(p\nmid n\) as well as the case of no positive losses.

For \(n=p^a r\) with \(a>0\) and \(p\nmid r\), all roots indexing positive terms have the same residue as \(x\) and hence the same prime-to-\(p\) component \(\xi\).
There are at most \(q=\varphi(p^a)\) such terms, enough when \(q\le e_v\).
For \(q>e_v\), only \(x^r-1\) needs to lie in \(K_v\) to deduce \(u(x-\xi)\ge1/e_v\), since the other factors are units.
The bound includes \(x=\xi\).
The norm of \(A-xB\) is strictly below \(M_v\), so its ratio to \(M_v\) is at most \(p^{-1/e_v}\).
The geometric sums for exponents prime to \(p\) are units, and \(\Phi_{p^a}(1)=p\) gives \(u(1-\omega)=1/q\) for each primitive \(\omega\).
Thus the term \((x-\xi\omega)B\) strictly dominates \(A-xB\).
Each positive loss is \((\log p)/q\), and their sum is at most \(\log p\le e_v\delta_v\) by discreteness and positivity of \(\delta_v\).
This argument includes \(p=2\) and needs no full local orbit.

The norm of the orbit product gives exactly the sum of the local losses after subtracting its logarithm from \(N\log M_v\).
Only finitely many places contribute, since away from finitely many primes both \(M_v\) and \(|\Delta|_v\) are one.
The two separate sums use the product formula for \(\Delta\) and \(n\) and the inequalities \(\delta_v\ge0,\ e_v\le D\).
Dividing by \(N\) yields (1), with upper bound \(D^2H_\Delta/\varphi(n)\) sufficient for the stated limit uniformly in the polynomial degrees.
The unit constant coefficient gives \(M_v\ge1\) when \(A(0)=1\).
Over \(\mathbb Q(\sqrt2)\), \(i\) has orbit size two and \(F_S/2\) is integral with unit constant term, giving loss \((\log2)/2\) and \(H_\Delta=(\log2)/2\).
This attains \(D H_\Delta/N\) and exceeds \(H_\Delta/N\).

### Integer specialization

Joint primitivity gives \(M_p=1\) for every prime, so the finite term of \(F\) is \(-\log c\).
The full rational orbit and \(e_p=1\) give \(c\mid g\) by applying (3) to every nonzero minor.
If \(p\mid(c,n)\), the reduction of \(x\) has order \(r\) in \(\mathbb F_p^\times\), forcing \(r\mid p-1\).
The only possibility with \(q=1\) would be \(n=2\), and otherwise all \(q\) factors for this \(\xi\) occur, so \(v_p(c)=1\).
Every other prime divisor of \(n\) is smaller than \(p\).

For \(s=v_p(g)>0\) choose a row with a unit entry modulo \(p^s\).
Dividing in that coordinate and using the minor equations recovers every scalar multiple in the other coordinate.
The polynomial of multipliers has a unit coefficient, so its \(\varphi(n)\)-th power has a unit coefficient by reduction to \(\mathbb F_p[z]\).
Since \(v_p(c)\le s\), the congruence determines \(v_p(c)=\min(s,v_p(\Phi_n(a_k,b_k)))\), including equality at the truncation point.
The remaining row values are multiples of this one modulo \(p^s\), proving (4) also when some rows vanish or \(g=1\).
For \(n=3,\ A=1+3z,\ B=1\) the coefficients \(3,9,9\) and the minor \(-3\) give \(c=g=3\).

### Source scope and limits

I accepted the root formula for nonzero complex polynomials and the absolute height convention from the recorded inspection of Smy08, arXiv:math/0701397v2, §1, and its local normalization discussion.
I checked their use here without repeating the original source audit.
The earlier prime-power calculation normalizes a uniformizer to one, so division by \(\varphi(p^a)\) in the cyclotomic field converts it to \(u(p)=1\).
The present argument proves this valuation directly and uses no return theorem or restriction on the earlier trace quotient.
I did not review the other conclusions of that claim, a bound on the complex average, existence of a polynomial relation in an application, or completion of a Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Number field estimate](../../claims/Yin_C_G0975_v2.md#orbit) | Every number field, independent polynomial pair, nonzero minor and primitive root of order at least three, both bounds and the limit for bounded field degree. |
| [Finding](#finding) | [Orbit heights](../../claims/Yin_C_G0975_v2.md#height) | Formula (2), all multiplicities, conjugacy, actual degree and the constant example. |
| [Finding](#finding) | [Local losses](../../claims/Yin_C_G0975_v2.md#local) | Both bounds in (3) at every finite place, their separate sums, and the ramified example testing the factor \(D\). |
| [Finding](#finding) | [Integer content](../../claims/Yin_C_G0975_v2.md#integer) | Jointly primitive pairs, both identities in (4), the common prime with the order, and the example at three. |
| [Finding](#finding) | [Height normalization](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total logarithmic measure, root formula, constants, absolute heights and weights under field extension. |
| [Finding](#finding) | [Valuation convention](../../claims/Yin_C_G0904_v124.md#statement) | Only the value assigned to a uniformizer in the earlier comparison. |
| [Finding](#finding) | [Prime-power roots](../../claims/Yin_C_G0904_v124.md#torsion) | Only the cyclotomic uniformizer calculation compared with the direct normalized valuation proof. |
