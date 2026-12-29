---
author: Yin
---

# Which volume bounds are equivalent to a small recurrence count?

<a id="statement"></a>
## The two conditions

On 29 December 2026 UTC I investigated [the number of integer solutions](../strategies/Yin_S_G0062.md#comparison) for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The research delegate assigned to test the count on families of positive limiting measure suggested the [one-step expansion argument](#spread).
I also use translations to compare the slopes at one length with the average slope at another.

Use the [recurrence, count \(A_P(N,R)\), degree \(d\), total logarithmic measure \(\mu>0\) and polynomial discriminant root \(\delta\)](Yin_C_G0986_v1.md#count).
Write \(\Lambda_N\) for the lattice of all its integer solutions of length \(N\ge d\), with the ordinary Euclidean norm.
Put
\[
 G_N=\det(VV^\top),\quad g_N=\log\operatorname{vol}\Lambda_N
     =\tfrac12\log G_N,\quad
 h_N=g_N/d,\quad H_N=h_N-\tfrac12\log(N/\delta).
\]
Here \(V\) has the columns of the successive powers modulo \(P\) as in the count.
All logarithms are natural.

Along any sequence of these polynomials with \(d\to\infty\), the following are equivalent.

1. For every choice of lengths with \(N/d\to\infty\) and \(N\le d^{3/2}\), we have \(\log A_P(N,8)=o(d)\).
2. For every fixed \(R>0\) and every \(N/d\to\infty\), we have \(\log A_P(N,R)=o(d)\).
3. For every \(N/d\to\infty\), we have \(H_N\to+\infty\).
4. We have \(\liminf\mu>0\), and for some fixed integer \(K\ge2\) and fixed \(C\) we have \(H_{Kd}\ge-C\) eventually.

The second requirement in condition 4 means \(\delta G_{Kd}^{1/d}\gg d\) at one fixed multiple of the degree.
It holds automatically if \(\delta\gg d\).
A sequence with a positive lower bound for \(\mu\) violating the count condition would therefore have a subsequence on which \(H_{Kd}\to-\infty\) for every fixed \(K\ge2\).

<a id="growth"></a>
## Growth of the volume

We have
\[
  g_d=0,\qquad \rho_N:=g_{N+1}-g_N\ \downarrow\ \mu,\qquad
  (N-d)\mu\le g_N\le(N-1)\mu+\tfrac d2\log(N/\delta).
  \tag{1}
\]
Indeed \(V=I_d\) at \(d\), and the [evaluation determinant bound](Yin_C_G0209_v1.md#gram-lower-certificate) gives the upper estimate.
For completeness, appending one entry gives
\[
  e^{2\rho_N}=1+\max_{u\ne0}
               \frac{|u_N|^2}{\sum_{j=0}^{N-1}|u_j|^2}
\]
over real solutions by the determinant formula for adding one column to \(V\).
The ratio cannot increase with \(N\) since the first entry can be dropped.
To bound it below, consider the two-sided real solution space on which forward shift is the companion action \(T\), with characteristic polynomial \(P\).
Give the space the length-\(N\) norm.
The shift factors through extension to length \(N+1\) followed by dropping the first entry.
All singular values of extension are at least one, and their product is \(e^{\rho_N}\) since it identifies the two lattices.
Dropping the first entry is a contraction.
Thus the [total logarithmic expansion](Yin_C_G0926_v1.md#statement) satisfies \(E(T)\le\rho_N\).
On the invariant real subspace from roots outside the circle, the absolute determinant is \(e^\mu\), so \(E(T)\ge\mu\).
Summing and then using the upper bound as \(N\to\infty\) at fixed \(P\) gives (1).

<a id="spread"></a>
## The spread and the extreme slopes

Use the [canonical filtration with the quotient metric](Yin_C_G0926_v1.md#filtration).
Write \(\lambda_-\) and \(\lambda_+\) for its least and greatest slopes on \(\Lambda_N\).
Let \(k\) be the rank of the first factor and \(l\) that of the last factor.
Then
\[
  \lambda_+-\lambda_-\le \rho_N,\quad
  h_N-(1-k/d)\rho_N\le\lambda_-\le h_N\le
  \lambda_+\le h_N+(1-l/d)\rho_N .
  \tag{2}
\]
Indeed \(T\) is a lattice automorphism by integral extension at both ends.
It acts irreducibly over \(\mathbb Q\), so every proper nonzero filtration vertex moves.
Apply [the simultaneous jump inequality (1)](Yin_C_G0926_v1.md#statement) and take the rank-weighted average of the slopes.
This argument needs no normality for \(T\).

<a id="restriction"></a>
## Bounds by shortening and lengthening

We also have
\[
  \lambda_-\ge h_{N-d+k}\quad(N\ge2d-k),
  \qquad
  \lambda_+\le h_{N+d-l}\quad(N\ge d).
  \tag{3}
\]
Here is the contraction argument.
Let \(X\) be the primitive first vertex of the source lattice, of rank \(k\) and slope \(\lambda_-\).
Suppose a list of linear contractions carries the source lattice into a target lattice and the images of \(X\) together span the target.
Saturate the sum of those images after each step.
For each contraction, take \(Y\subseteq X\) to be the preimage in \(X\) of the real span of all preceding images.
It is primitive in \(X\) and has log covolume at least \(\lambda_-\operatorname{rank}Y\), also for \(Y=0\).
The quotient \(X/Y\) thus has log covolume at most \(\lambda_-\operatorname{rank}(X/Y)\).
The contraction followed by orthogonal projection induces a contraction of this quotient onto a finite-index sublattice of the new quotient in the target.
The kernel has been removed because the preceding span and maps are rational in the lattice bases.
The projected log covolume can only decrease, and saturation can only decrease it further.
Adding these bounds gives average slope at most \(\lambda_-\) in the target.

Take as contractions the restrictions to length \(N-d+k\) starting at \(i=0,\ldots,d-k\).
On initial states these are \(T^i\).
The spans of the successive sums of images grow at least one dimension per step until full rank, since otherwise the current nonzero rational space is invariant.
This proves the first inequality.

Use the same argument from \(\Lambda_N^*\) to \(\Lambda_{N+d-l}^*\) with the adjoints of the length-\(N\) restrictions starting at \(i=0,\ldots,d-l\).
In dual bases the maps are powers of the transpose companion action, still irreducible.
Indeed, the first vertex of the source dual has slope \(-\lambda_+\) and rank \(l\).
A primitive dual sublattice is the dual of the quotient by its annihilator, with reciprocal volume by the orthogonal quotient metric.
Thus the points of the dual polygon come from replacing \((r,y)\) of the primitive sublattice data by \((d-r,y-g_N)\), reversing the slopes and changing their signs.
The target dual has average slope \(-h_{N+d-l}\), proving the second inequality.

<a id="bounds"></a>
## Passing from volumes to counts

For \(B>0\) let \(C_N(B)=\#\{u\in\Lambda_N:\|u\|\le\sqrt d B\}\).
For every \(0<\gamma\le e^{\lambda_-}\) we have
\[
  \log^+(B/e^{h_N})\le\frac{\log C_N(B)}d
  \le\inf_{s>0}\left\{\frac{\pi B^2}{s^2}
                   +\frac12\log(1+s^2/\gamma^2)\right\}
  \le\sqrt{2\pi}\, B/\gamma .
  \tag{4}
\]
The lower bound is the [translated cube argument](Yin_C_G0986_v1.md#count) with side \(B\), retaining the actual covolume and counting at least the origin.
For the upper bound count each point using its contribution to the [Gaussian mass](Yin_C_G0926_v5.md#gaussians).
The [determinant inequality (B)](Yin_C_G0926_v8.md#determinant) applied with \(W=s^2I\) bounds this mass by \((1+s^2/\gamma^2)^{d/2}\).
Take \(s^2=\sqrt{2\pi}B\gamma\) and use \(\log(1+x)\le x\) for the last bound.
Taking \(s=B\) instead gives the alternative upper bound \(\log^+(B/\gamma)+\pi+\tfrac12\log 2\).
In particular, at every length the normalized log count differs from the lower bound by at most \(\rho_N+\pi+\tfrac12\log 2\) by (2).

<a id="equivalence"></a>
## Proof of the equivalence

Use \(B=R\sqrt{N/\delta}\) so that \(C_N(B)=A_P(N,R)\).
Condition 3 implies condition 2 by (3) and (4), with \(\gamma=\exp(h_{N-d+1})\) when \(N/d\to\infty\), since \((N-d+1)/N\to1\).
Condition 2 implies condition 1.

Suppose condition 1 holds.
A subsequence with \(\mu\to0\) would allow \(N=d\min(\lfloor1/\mu\rfloor,\lfloor\sqrt d\rfloor)\) eventually on it.
Then \(H_N\le1\) by (1), contradicting (4) at \(R=8\).
If no fixed \(K,C\) work, choose for each successive \(K\to\infty\) a later polynomial with \(d\ge K^2\) and \(H_{Kd}<-K\).
Again (4) contradicts condition 1.
Both selections extend to lengths on the full sequence by using \(N=d\lfloor\sqrt d\rfloor\) elsewhere.
This proves condition 4 and the asserted subsequence consequence, the latter by monotonicity of \(h_N\) and diagonal selection with \(H_{Kd}<-K\).

Finally condition 4 gives, for \(N\ge Kd\), by (1),
\[
 H_N\ge -C+(N/d-K)\mu-\tfrac12\log(N/(Kd)).
\]
This gives condition 3.
The automatic bound when \(\delta\gg d\) follows from \(h_{Kd}\ge0\).
The equivalence does not settle either requirement of condition 4 in general.

## Assessment history

### Decision slopes

| Field | Value |
| --- | --- |
| date | 2026-12-29T18:14 |
| status | proved |
| reason | I accept the bounds on both extreme slopes, the count estimates and the four equivalent conditions. The nonuniform choice of a fixed multiple uses the entire subsequence argument, and no general lower bound at that multiple follows here. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Equivalence](#statement) | All four conditions on each sequence, the fixed multiple, automatic case and common subsequence. |
| argument | [Growth](#growth) | All lengths in (1), norm change, real expanding subspace and limit at fixed polynomial. |
| argument | [Spread](#spread) | Integral shift, crossing ranks and both weighted extremes in (2). |
| argument | [Restriction](#restriction) | Quotient contractions, saturation, spanning, dual polygon and both endpoint domains in (3). |
| argument | [Counts](#bounds) | Every positive radius and permitted scale in (4), the alternative bound and additive error. |
| argument | [Implications](#equivalence) | Shortened length, fixed radii, capped choices, extensions and diagonal subsequence, eventual linear growth. |
| dependency | [Recurrence](Yin_C_G0986_v1.md#count) | Polynomial hypotheses, initial coordinates, energy, measure, discriminant, covolume and translated cube. |
| dependency | [Evaluation estimate](Yin_C_G0209_v1.md#gram-lower-certificate) | Equation (2) with all roots and the absolute discriminant from the squared Vandermonde modulus. |
| dependency | [Expansion and jumps](Yin_C_G0926_v1.md#statement) | Exterior norms and (1) for an arbitrary integral automorphism. |
| dependency | [Filtration](Yin_C_G0926_v1.md#filtration) | Primitive minima, log volume sign, quotient metric and duality. |
| dependency | [Gaussian mass](Yin_C_G0926_v5.md#gaussians) | Width and exponent in the real span. |
| dependency | [Determinant bound](Yin_C_G0926_v8.md#determinant) | Inequality (B) at every positive scalar shape and admissible lower slope bound. |
| review | [R2720](../audits/reviews/Yin_R_G2720_v1.md#finding) | Independent review of the slope comparison, counts and sequence quantifiers. |

## Current assessment

[Selected decision](#decision-slopes)
