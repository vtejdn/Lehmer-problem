---
author: Yin
---
# Review of the rotation bound and its Salem family

<a id="finding"></a>
## The energy inequality, simultaneous tests and arithmetic example

At 2026-12-10T08:22 an agent outside the proof development independently checked all five mathematical sections of [G0909 v2](../../claims/Yin_C_G0909_v2.md#energy-drop).
The reviewer worked from the fixed claim and its mathematical inputs without consulting exploration notes, development dialogue or earlier review findings.

For a degree-preserving power \(a\), the powered polynomial lists each of the \(d\) conjugates once.
The product over the nonidentity rotations on the diagonal is \(a^d|\prod_i\alpha_i|^{a-1}=a^d\).
The off-diagonal product in absolute value is the square of the absolute Vandermonde quotient for the two power bases, hence is \(I_a^2\).
The power-basis determinant computes this index even when a prime dividing \(a\) ramifies.
The radial normalization contributes \(2d(a-1)m\), and the constant term in the disk majorant contributes \(d^2(a-1)(\log 2)/N\).
In its Fourier part the ordered-pair sum factors as \(|b_k|^2\), and the negative character sum gives the multiplier \(1-a\mathbf1_{a\mid k}\).
The substitution \(t=r^a\) gives \(aw_{aj,N}=w_{j,N/a}\), while \(u(z^a)=u(z)^a\) identifies the powered moments.
These calculations give (1), including \(N=a\), where the subtracted energy is zero and the rotated majorants sum to \(\log 2\).
The strict-record reduction applies to all positive powers simultaneously because a torsion quotient of two distinct conjugates gives a lower-degree unit with the same positive logarithmic measure.

For \(a=2\) the multiplier is \(+1\) on odd frequencies and \(-1\) on even frequencies.
At \(N=2Ld\), (1) bounds the index-subtracted sum below by \((1-1/(2L))\log 2-2m\).
The fixed tripling inequality bounds \(T_{3,N}\) above by \(4m-\log 3+(\log 2)/(2L)\), giving (2) as \(m\to0\).
Taking \(a=3\) and \(N=3Ld\) gives both constants in (3).
For a cyclotomic factor of conductor prime to \(p\), its roots map back into the factor, forcing \(D_p=0\).
When \(p\) divides the conductor, each image has at least \(p-1\) preimages in that factor.
For odd \(p\) these alternatives exclude the proposed simultaneous torsion control.

On the stated Salem progression, the unique exterior root makes one fiber of every positive powering a singleton, and Galois transitivity makes all fibers singletons.
The fixed family and doubling results supply irreducibility, the positive limiting logarithmic measure and the auxiliary unit norms.
The two highest powers \(X^d+X^{d-1}\) exclude every nontrivial substitution.
Independent polynomial multiplication reproduced the doubling numerator and the tripling numerator.
Dividing the tripling numerator by \(\alpha^3-1=(\alpha-1)\Phi_3(\alpha)\) leaves \(-3\alpha(\alpha-1)^2(\alpha+1)^3\Phi_8(\alpha)\Phi_5(\alpha)\).
Taking norms gives \(|D_3|=3^d(n-7)^2\), alongside the doubling value \(2^d(n-7)^2\).
For the two rotation indices, multiplication over \(\mathbb Z[X]\) and over \(\mathbb Z[\zeta_3][X]\) gave respectively \(2X\Phi_{12}\) and \(V_{\zeta_3}V_{\bar\zeta_3}=3\Phi_{18}^2\).
The rotation denominators have unit absolute norm by \(P_n(-1)=1\), \(|\operatorname{Res}(P_n,\Phi_3)|=1\) and \(|\operatorname{Res}(P_n,f)|=1\).
Removing the respective diagonal factors gives \(I_2^2=|\operatorname{Res}(P_n,\Phi_{12})|\) and \(I_3=|\operatorname{Res}(P_n,\Phi_{18})|\).

For each of the six table entries, exact division verified that the specified \(A\) represents \(X^nf-g\) modulo \(\Phi_s\).
Integer resultants with the reduced numerators gave \(2,2,9,1,1,64\) in the displayed order.
The corresponding norms of \(X-1\) are \(2,2,1,1,1,1\), giving the claimed quotient norms.
Since \(n\bmod18=8,14,2\) as \(h\bmod3=0,1,2\), the value \(64\) occurs precisely at \(h\equiv1\bmod3\).
Thus (4) holds throughout the progression and \(d^{-1}\log |D_p|\to\log p\) for \(p=2,3\), while the family's limiting logarithmic measure remains positive.

For the final covariance identities, every reflected root of the base polynomial gives a complete fiber of \(n\) reflected roots with the original multiplicity.
The factor \(b_k(P)\) therefore suppresses all \(n\nmid k\), even if \(n\mid pk\).
At \(k=nj\), both moments gain a factor \(n\), the weight loses a factor \(n\), and the mixed sum is normalized by \(ne\).
This gives the stated identities throughout the domain of \(T\), where the base degree \(e\) is positive.
The proof supports all five sections with the cited finite-band and Salem-family results at their stated scopes.
The family limit and the finite tests leave the lower bound on arbitrary strict records open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Whole-claim finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Whole-claim finding](#finding) | [Energy drop](../../claims/Yin_C_G0909_v2.md#energy-drop) | Degree-preserving powers, the energy inequality and the strict-record hypothesis. |
| [Whole-claim finding](#finding) | [Rotation identity](../../claims/Yin_C_G0909_v2.md#rotation) | Diagonal and discriminant factors, Fourier coefficients and exact weight scaling. |
| [Whole-claim finding](#finding) | [Simultaneous tests](../../claims/Yin_C_G0909_v2.md#joint-test) | Both bandwidth choices, limit signs and cyclotomic exclusion. |
| [Whole-claim finding](#finding) | [Primitive Salem family](../../claims/Yin_C_G0909_v2.md#primitive-salem) | Both mixed resultants, both power-order indices and every entry of the small-norm table. |
| [Whole-claim finding](#finding) | [Root substitution](../../claims/Yin_C_G0909_v2.md#lift-covariance) | Full multiplicities and degree normalization for all primes and positive substitution exponents. |
| [Whole-claim finding](#finding) | [Finite-band inequality](../../claims/Yin_C_G0909_v1.md#finite-band) | Definition of the weights and the tripling bound. |
| [Whole-claim finding](#finding) | [Disk majorant](../../claims/Yin_C_G0909_v1.md#majorant) | Constant term and signed Fourier coefficients used for rotations. |
| [Whole-claim finding](#finding) | [Reflected distances](../../claims/Yin_C_G0909_v1.md#transfer) | Rotation, powering and radial normalization at the input interface. |
| [Whole-claim finding](#finding) | [Strict records](../../claims/Yin_C_G0904_v46.md#records) | Equal-measure degree descent for collisions. |
| [Whole-claim finding](#finding) | [Power-order index](../../claims/Yin_C_G0231_v1.md#powered-order-index) | Absolute Vandermonde quotient and equality of degrees. |
| [Whole-claim finding](#finding) | [Salem progression](../../claims/Yin_C_G0905_v2.md#family) | Irreducibility, exterior root and its limit used as fixed inputs. |
| [Whole-claim finding](#finding) | [Doubling formula](../../claims/Yin_C_G0905_v2.md#signed-resultant) | Doubling numerator, auxiliary norms and the value at one. |
