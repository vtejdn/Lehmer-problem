---
author: Yin
---

# How far a unitary change must move a small integral polynomial

<a id="origin"></a>
## Many small rotations

I developed these bounds for Sheng Yin on 28 December 2026 UTC for [the arbitrary support test in S39](../strategies/Yin_S_G0039.md#returns) under [Yin's continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of the [common problem](../tasks/Yin_T_G0002_v1.md#contract).
The [bounded rank obstruction](Yin_C_G0957_v2.md#rank) compares the input and output to two unitary matrices.
I measure the individual rotations between those matrices and estimate the cost of replacing the second unitary spectrum by the directions of the output roots.
This permits use of a quadratic lower bound even though the direct polar comparison is in absolute mean.

<a id="statement"></a>
## Two necessary estimates

Suppose \(A\) is a normal operator on a \(d\)-dimensional complex Hilbert space with monic irreducible reciprocal integral characteristic polynomial \(P\), \(P(0)=1\), and every positive power of a root has degree \(d\).
Write \(\mu=m(P)>0\) for the logarithmic Mahler measure and put
\[
             L=1+\log\log(3+1/\mu),\qquad R=\mu^{-1/2}/L^2 .
\]
This includes [shrinking strict records](Yin_C_G0933_v35.md#records).
Let \(V\) be unitary with \(Q=\chi_{VA}\) integral and \(Q\ne P\).
Write \(\theta_1\ge\cdots\ge\theta_h>0\) for the absolute principal arguments of the eigenvalues of \(V\) different from one, counted with multiplicity, so \(h=\operatorname{rank}(I-V)\).
Use \(U\) for the unitary polar factor of \(A\).
Let \(D\) be the largest absolute difference of counts in any half-open arc between the spectrum of \(VU\) and the radial projection of the spectrum of \(VA\) to the circle, counting algebraic multiplicities.

For all sufficiently small \(\mu\), with absolute constants,
\[
 \begin{split}
   \sum_{j=1}^h\theta_j\big(1+\log(\pi/\theta_j)\big)
                                      &\gg\mu^{-1/3},                  \tag{1}\\
   \mu D+\sum_{j=1}^h j\,\theta_j     &\gg R^2.                       \tag{2}
 \end{split}
\]
If both \(A\) and \(V\) preserve a common nondegenerate Hermitian form of negative index \(\kappa\), then
\[
                              D\le10\kappa.                           \tag{3}
\]
In particular \(h\gg\mu^{-1/3}\), and \(h\gg R\) whenever \(\kappa\le c_0 R^2/\mu\) for a sufficiently small absolute \(c_0>0\).
The output may have measure zero.
No rationality of the operators or common lattice is needed.

<a id="rotation"></a>
## The effect of one rotation

Use normalized Haar measure \(\nu\) on the circle, and set \(F_B(z)=\det(I-zB)\) for any square matrix \(B\).
For a unitary \(W\) put \(S=I+(e^{i\phi}-1)vv^*\), with \(\|v\|=1\) and \(0<\theta=|\phi|\le\pi\).
The rank-one determinant identity gives
\[
       \frac{F_{SW}(z)}{F_W(z)}
            =\frac{1-e^{i\phi}\Theta(z)}{1-\Theta(z)},\qquad
       \Theta=\frac{a-1}{a+1},\qquad
       a(z)=v^*(I+zW)(I-zW)^{-1}v .
\]
Indeed \(zv^*W(I-zW)^{-1}v=(a-1)/2\).
By the spectral theorem \(a\) has positive real part in the open disk and purely imaginary values almost everywhere on the boundary.
Hence \(\Theta\) maps the disk to itself, vanishes at zero and has boundary values of modulus one almost everywhere.
They carry \(\nu\) to \(\nu\), since every positive power has integral zero by the mean value property and dominated convergence, and the negative moments are their conjugates.

For an analytic logarithm of a quotient in the disk we always take value zero at zero.
Here the logarithm is the difference of the two analytic logarithms of \(1-e^{i\phi}\Theta\) and \(1-\Theta\) with that normalization.
Its boundary value therefore has the distribution of
\[
                    \log(1-e^{i(t+\phi)})-\log(1-e^{it})
\]
with uniform \(t\), using the arguments in \([-\pi/2,\pi/2]\).
The real part has absolute mean \(O(\theta(1+\log(\pi/\theta)))\).
For \(0<\theta<1/4\), integrate the absolute values of the individual logarithms within distance \(2\theta\) of either singularity.
Each of those integrals is \(O(\theta(1+|\log\theta|))\) by comparison with the logarithm of distance.
On the complement use the bound by a constant times \(\theta\) divided by distance to the nearer singularity, by differentiating \(\log|2\sin(t/2)|\).
For larger \(\theta\) bounded absolute mean suffices.

The imaginary part \(Y\) equals \(\phi/2\) except for a correction of \(-\operatorname{sgn}(\phi)\pi\) on an arc in the \(t\) variable of probability \(\theta/(2\pi)\), by the [argument of each linear factor](Yin_C_G0934_v15.md#phase).
Thus \(\|Y\|_\infty\le\pi\) and \(\|Y\|_1\le\theta\).
Factor \(V\) into successive rotations on its orthogonal eigenlines in the indicated order, starting at \(U\).
The real parts add to \(\log|F_{VU}/F_U|\), giving an upper bound for its absolute mean by a constant times the sum in (1).
The imaginary parts \(Y_j\) on the original circle satisfy
\[
 \left\|\operatorname{Im}\log(F_{VU}/F_U)\right\|_2^2
       =\Big\|\sum_j Y_j\Big\|_2^2
       \le\pi\sum_{j=1}^h(2j-1)\theta_j,                              \tag{4}
\]
since \(\int |Y_iY_j|\,d\nu\le\pi\theta_j\) for \(i\le j\).
This needs no independence.

<a id="mean"></a>
## Absolute mean and the cost of projecting the spectrum

Put \(B=VA\), \(B_0=VU\).
The singular values of \(B\) are the absolute eigenvalues of \(A\), their product is one, and \(B_0\) is its unitary polar factor.
By [C950 v1 (1)](Yin_C_G0950_v1.md#polar),
\[
 m(Q)\le\mu,\qquad
 \|\log|F_A/F_U|\|_1\le\mu,\qquad
 \|\log|F_B/F_{B_0}|\|_1\le2\mu .
\]
Since \(Q\) is monic of degree \(d\) and differs from \(P\), it is coprime to \(P\).
The [linear span separation, C933 v183 (17)](Yin_C_G0933_v183.md#separation), with its [degree assumptions](Yin_C_G0933_v183.md#records) and span parameter one, gives
\[
             \int\log^+|Q/P|\,d\nu\gg\mu^{-1/3}.
\]
Reversal preserves this integral by inversion on the circle.
The last two absolute mean estimates and the real part comparison for the rotations now prove (1).

For invertible \(M\) put \(G_M(z)=\prod_x(1-zx/|x|)\) over all eigenvalues \(x\) of \(M\).
We have \(G_A=F_U\).
For each \(x\) and \(|z|=1\),
\[
                    |1-zx|^2\ge |x|\,|1-zx/|x||^2 .
\]
Thus \(\log|F_B/G_B|\ge0\) almost everywhere by the determinant modulus, and its mean is \(m(Q)\) by the root formula.
For the analytic logarithm
\[
                        f=\log(G_B/F_{B_0})=X+iY
\]
this gives \(\|X\|_1\le3\mu\) on the circle.
Also \(\|Y\|_\infty\le\pi D\).
Indeed the slopes of the arguments of the two lists cancel away from their zeros and the jumps in the difference sum to \(\pi\) times a signed count difference.
Inversion of the circle reverses the arcs without changing the supremum for endpoints off the spectra.
Hence the oscillation is bounded by \(\pi D\) and the mean is zero.

All these normalized analytic logarithms of circle factors have radial limits in \(L^4\).
Their arguments are bounded, and for radius \(r\ge1/2\) their real parts are dominated in absolute value by a constant plus the absolute boundary logarithm, since \(|1-r e^{it}|\ge\sqrt r\,|1-e^{it}|\).
Consequently \(\int f^2\,d\nu=\int f^4\,d\nu=0\) by the mean value property.
Taking real parts yields
\[
       \|X\|_2=\|Y\|_2,\qquad
       \int(X^4+Y^4)\,d\nu=6\int X^2Y^2\,d\nu ,
       \qquad \|X\|_4\ll\|Y\|_4
\]
by Cauchy–Schwarz.
Interpolation now saves a factor proportional to the absolute mean,
\[
        \|Y\|_2^2\le\|X\|_1^{2/3}\|X\|_4^{4/3}
                \ll(\mu D)^{2/3}\|Y\|_2^{2/3},
         \qquad \|Y\|_2^2\ll\mu D .                                  \tag{5}
\]
This includes the case \(D=0\).

Apply [C909 v7 (3)](Yin_C_G0909_v7.md#coefficients) to \(F_B/F_A\) with radial projection and no cyclotomic correction.
Both polynomials are integral with constant one, a nontorsion pole survives, and their sum of measures lies in \([\mu,2\mu]\).
The entire coefficient norm \(Z\) of \(-\log(G_B/G_A)\) dominates the prefix norm in that bound with zero error term.
It follows that \(Z(1+\log\log(3+Z))^2\gg\mu^{-1/2}\), hence \(Z\gg R\) by separating \(Z\ge1/\mu\).
The analytic logarithm has zero constant coefficient, so \(Z^2=2\|\operatorname{Im}\log(G_B/G_A)\|_2^2\) by Parseval.
Decomposing it through \(F_{B_0}\) and applying (4) and (5) proves (2).

<a id="index"></a>
## Projected counts in a common Hermitian form

Let \(J\) represent the common form in an orthonormal eigenbasis of \(A\).
Since \(A^*JA=J\), its entry \(J_{ij}\) vanishes unless \(\bar x_i x_j=1\) for the corresponding eigenvalues \(x_i,x_j\).
This condition survives projection, so \(U\) preserves the form as well.
The exterior eigenvectors of \(A\) span a totally isotropic subspace and likewise for the interior eigenvectors.
Each has dimension at most \(\kappa\), by injective projection to the negative subspace.
Thus \(B,B_0\) preserve \(J\) and
\[
                    \operatorname{rank}(B-B_0)
                    =\operatorname{rank}(A-U)\le2\kappa .
\]

First take an arc with endpoints outside both projected spectra.
Choose \(|\omega|=1\) taking its initial endpoint to one by multiplication.
For \(M=B,B_0\) use the Cayley transform
\[
                    Z_M=i(I+\omega M)(I-\omega M)^{-1}.
\]
It satisfies \(Z_M^*J=JZ_M\) by multiplication using \(M^*JM=J\).
The two transforms differ by rank at most \(2\kappa\) by the resolvent identity.
The function \(i(1+e^{it})/(1-e^{it})=-\cot(t/2)\) increases on \((0,2\pi)\).
The complementary arc therefore corresponds on the circle to real eigenvalues of \(Z_M\) greater than a common threshold \(s\) which is an eigenvalue of neither transform.
The Möbius map preserves multiplicities and takes precisely the circle eigenvalues to the real line.

For a \(J\)-self-adjoint matrix \(Z\) and such a threshold, the number of real eigenvalues above \(s\) differs from the positive inertia of \(J(Z-sI)\) by at most \(3\kappa\).
To see this, generalized eigenspaces for \(\lambda,\lambda'\) are \(J\)-orthogonal unless \(\lambda'=\bar\lambda\).
Move a sufficiently high power of \(Z-\lambda I\) across the form, using invertibility of \(Z-\bar\lambda I\) on the other space.
Thus each real primary space and each pair of conjugate nonreal primary spaces is nondegenerate.
The sum of spaces in the upper half-plane is totally isotropic and so is the sum in the lower half-plane.
Hence the total nonreal dimension is at most \(2\kappa\), which bounds its entire inertia contribution.
On a real primary space at \(\lambda\), scale the nilpotent part to zero along a real segment.
The restricted Hermitian matrices remain nonsingular, so the positive inertia there is that of \((\lambda-s)J\) on the space.
The error compared with counting the whole space or none according to \(\lambda>s\) is its negative index for \(J\).
The sum of these errors is at most \(\kappa\).

The two positive inertias differ by at most \(2\kappa\), since a positive subspace loses at most that dimension upon intersection with the kernel of the difference.
This bounds the difference of circle counts on the complementary arc by \(8\kappa\).
The off-circle spectrum of \(B\) has at most \(2\kappa\) members by the same nonreal dimension bound for \(Z_B\), and \(B_0\) is unitary.
Thus adding their radial projections and using equality of the total projected counts gives (3), also for every half-open arc by a small shift of both endpoints.
The proof permits nontrivial Jordan blocks of \(B\).

<a id="trace"></a>
## Consequences for trace coordinates

Suppose \(P(z)=z^n S(z+z^{-1})\) has totally real trace and \(\ell\) exterior roots.
Use the [matrix of C957 v1](Yin_C_G0957_v1.md#strict) for any self-adjoint \(H\) of characteristic polynomial \(S\) on a real Euclidean space and any orthogonal \(T\ne I\) there,
\[
             A=\frac12\begin{pmatrix}H&H^2-4I\\ I&H\end{pmatrix},
             \qquad V=\operatorname{diag}(T,I).
\]
The positive metric \(\operatorname{diag}(I,|4I-H^2|)\) makes \(A\) normal and \(V\) orthogonal.
Indeed rescaling the second coordinate on each trace eigenline makes the corresponding block of \(A\) symmetric or orthogonal.
The common preserved form \(\operatorname{diag}(I,4I-H^2)\) has negative index \(\ell\).
There are no endpoint traces since \(P\) is irreducible of positive measure.

The [determinant calculation of C957 v1](Yin_C_G0957_v1.md#test) works over the reals.
A minus-one eigenvalue of \(T\) gives roots at both endpoints of \(Q\).
In its absence
\[
 Q(\pm1)=P(\pm1)/\Delta,\qquad
 \Delta=\det\big(2(I+T)^{-1}\big)=\prod_{j=1}^h\sec(\theta_j/2)>1 ,
\]
where the angles are those of \(T\) away from one, also those of \(V\) away from one.
The product follows by pairing conjugate eigenvalues.
Thus \(Q\ne P\) in both cases.
If \(Q\) is integral and \(\ell\le c_0 R^2/\mu\), then
\[
                           \sum_j j\,\theta_j\gg R^2.                  \tag{6}
\]
This covers in particular a single exterior root at sufficiently small measure.

Without a minus-one eigenvalue, put \(g=\gcd(|P(1)|,|P(-1)|)\).
A Bézout combination gives \(g/\Delta\) a positive integer, so \(g>1\).
Integrating \(\tan t\ge t\) gives \(\sum_j\theta_j^2\le8\log\Delta\le8\log g\).
By Cauchy–Schwarz in (6),
\[
                     h\gg R^{4/3}/(\log g)^{1/3}.                     \tag{7}
\]
In this same case an integral output must satisfy (1) even if \(\ell\) is unrestricted.

<a id="lattice"></a>
## Varying the lattice

For a lattice and operator as in the [group theorem of C957 v2](Yin_C_G0957_v2.md#statement), use \(k\) for the nullity of the trace operator modulo two and let
\[
              r_*=\begin{cases}
                    R,&\ell\le c_0R^2/\mu,\\
                    \mu^{-1/3},&\ell>c_0R^2/\mu .
                   \end{cases}
\]
All four conclusions there hold for \(k\le c_1 r_*\) and sufficiently small \(\mu\), for an absolute \(c_1>0\).
Moreover every proper nonzero splitting in its third conclusion has \(\min(r,n-r)\gg r_*\).
When \(S(0)\) is odd,
\[
                              \log|G|\ll 1+n/r_* .                     \tag{8}
\]

In fact the [rank estimate (5) in C957 v2](Yin_C_G0957_v2.md#square) uses no fixed bound on \(k\).
After scaling the coordinates, the square of a member not linear over the trace field acts as \(\operatorname{diag}(T^2,I)\) with \(\operatorname{rank}(I-T^2)\le k\log 2/\log(2/\sqrt3)\).
The output of this square applied on the left of \(A\) is integral by lattice preservation.
If \(T^2\ne I\), the rank bound from (1) or (6) contradicts this upper bound for sufficiently small \(c_1\).
The argument for [one common line](Yin_C_G0957_v2.md#line) now applies unchanged.
Both [complementary outputs](Yin_C_G0957_v2.md#compressions) are integral even though the second sign change need not preserve the lattice.
Thus each nontrivial one has rank of the change at least a constant times \(r_*\).
Finally, for odd \(S(0)\) the [independent sign changes](Yin_C_G0957_v2.md#characters) on distinct nontrivial character spaces have total moving dimension at most \(n\), giving (8) including the bounded group case.

These constraints do not produce a change with integral output of positive measure.
In particular they leave large movements in many trace coordinates open.

<a id="attribution"></a>
## Attribution of the boundary measure identity

The independent reviewer identified the boundary measure assertion in the proof for one rotation as Löwner's lemma.
I checked the attribution on [printed p. 49 of FPR96](../audits/literature/FPR96/readme.md#edition).
The argument above proves the disk case it uses.

## Assessment history

### Decision weighted-angles

| Field | Value |
| --- | --- |
| date | 2026-12-28T07:17 |
| status | proved |
| reason | I accept (1) through (8) after checking the moment calculation, the common form and the isolated review. In (7) the output is integral, minus one is absent from the trace isometry and the exterior count satisfies the condition of (6). |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Estimates](#statement) | Both lower bounds, arc discrepancy and the rank implications. |
| argument | [One rotation](#rotation) | Unitary factors, boundary distribution and the weighted sum of angles. |
| argument | [Projection](#mean) | Absolute mean, fourth moments, interpolation and the coefficient comparison. |
| argument | [Indefinite form](#index) | Cayley transforms, inertia, multiplicities and projected counts. |
| argument | [Trace case](#trace) | Exterior count, integral endpoints and absence of the eigenvalue minus one in (7). |
| argument | [Lattices](#lattice) | Growing nullity, splitting dimensions and the size of the isometry group. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Degree condition on shrinking records. |
| dependency | [C957 v2](Yin_C_G0957_v2.md#rank) | Earlier comparison at bounded rank. |
| dependency | [C934 v15](Yin_C_G0934_v15.md#phase) | Arguments of individual circle factors. |
| dependency | [C950 v1](Yin_C_G0950_v1.md#polar) | Polar comparison in absolute mean. |
| dependency | [C933 v183](Yin_C_G0933_v183.md#records) | Hypotheses on the input. |
| dependency | [C933 v183](Yin_C_G0933_v183.md#separation) | Single integral comparator of equal degree. |
| dependency | [C909 v7](Yin_C_G0909_v7.md#coefficients) | Radial projection without a correction or error list. |
| dependency | [C957 v1](Yin_C_G0957_v1.md#strict) | Positive metric and common preserved form for trace coordinates. |
| dependency | [C957 v1](Yin_C_G0957_v1.md#test) | Determinant at the endpoints. |
| dependency | [C957 v2](Yin_C_G0957_v2.md#statement) | Four group conclusions in the new range. |
| dependency | [C957 v2](Yin_C_G0957_v2.md#square) | Rank of the square before bounding the nullity. |
| dependency | [C957 v2](Yin_C_G0957_v2.md#line) | Common line for the involutions. |
| dependency | [C957 v2](Yin_C_G0957_v2.md#compressions) | Integrality on both summands. |
| dependency | [C957 v2](Yin_C_G0957_v2.md#characters) | Individual sign changes and dimension count. |
| review | [R2448](../audits/reviews/Yin_R_G2448_v1.md#finding) | Isolated independent review of both rotation bounds, the count comparison, the trace and lattice applications and their direct inputs. |

## Current assessment

[Selected decision](#decision-weighted-angles)
