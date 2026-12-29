---
author: Yin
---

# The limiting zeros of square remainders for repeated trace multipliers

<a id="origin"></a>
## Fixed multipliers

I developed this argument as a research delegate for Sheng Yin on 29 December 2026 UTC under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).

For [the square remainder test](../strategies/Yin_S_G0053.md#remainder), can a high power of a fixed cyclotomic trace multiplier suppress the cost from roots outside the trace interval?
I examine the asymptotics for a fixed input and a fixed multiplier, including ties among the singularities and cancellations in the leading coefficient.
The order of these choices leaves open the simultaneous variation of the input and the multiplier along [shrinking strict records](Yin_C_G0933_v35.md#records).

<a id="cost"></a>
## Cost and location of the zeros

Take a monic squarefree \(D\in\mathbb Z[t]\) of degree \(2g\ge2\) and a monic \(Q\in\mathbb Z[t]\) of degree \(g\) with \(D\equiv Q^2\bmod 4\).
For the [power traces](Yin_C_G0966_v1.md#statement) of a sufficiently small record, take \(D=Q_2Q_4\) and \(Q=Q_2\) by [the dyadic congruence in trace coordinates](Yin_C_G0966_v1.md#trace).

Fix any monic \(V\in\mathbb Z[t]\) of degree \(d\ge1\).
With the monic branch \(f=\sqrt D\) at infinity, let
\[
 N_h=g+dh,\qquad A_h=[V^h f]_{\infty,+},\qquad
 B_h=(A_h^2-DV^{2h})/4,\qquad h=0,1,\ldots .
\]
The bracket takes the terms of nonnegative degree in \(t\).
Writing \(f=Q(1+2Y)\) gives \(Y+Y^2=(D-Q^2)/(4Q^2)\), so the coefficients of \(Y\in t^{-1}\mathbb Z[[t^{-1}]]\) are integral by recursion.
It follows that \(A_h\equiv V^hQ\bmod 2\) and \(B_h\) is integral.
The nonsquare \(D\) gives \(B_h\ne0\), and \(V^h f-A_h=O(1/t)\) at infinity gives \(\deg B_h<N_h\).

Use \(z=e^{i\theta}\), \(t=z+z^{-1}\), \(d\omega=d\theta/(2\pi)\), \(C^\sharp(z)=z^{\deg C}C(t)\) and the [logarithmic Mahler measure](../audits/literature/Den09/Yin_U001.md#mahler-measure) \(m\).
There is a number \(R=R(D,V)>1\), defined below, satisfying
\[
 \max_{D(r)=0}|V(r)|\ \le R\ \le
 \max_{D(s)V'(s)=0}|V(s)|.
 \tag{1}
\]
For \(I_R=\int\log\max(R,|V(2\cos\theta)|)\,d\omega\) and \(\rho(C)=m(C^\sharp)-\log|\operatorname{lc}C|\) we have
\[
 \begin{aligned}
  \deg B_h&=N_h-O_{D,V}(1),&
  \limsup_{h\to\infty}\frac{\log|\operatorname{lc}B_h|}{h}&\le\log R,\\
  \lim_{h\to\infty}\frac{m(B_h^\sharp)}h&=\log R+I_R,&
  \liminf_{h\to\infty}\frac{\rho(B_h)}h&\ge I_R.
 \end{aligned}                                                    \tag{2}
\]
The zeros of \(B_h\), counted with multiplicity and mass \(1/h\) each, converge weakly on \(\mathbb C\) to the measure
\[
       \int\sum_{V(s)=Re^{i\theta}}\delta_s\,d\omega .
 \tag{3}
\]
In particular \(dh+o(h)\) zeros lie outside \([-2,2]\).

<a id="expansion"></a>
## Expansion in inverse powers of the multiplier

For \(u\) near zero and nonzero, interpolate the values \(f(s)\) at the \(d\) solutions of \(V(s)=1/u\) by the polynomial
\[
 L(u,t)=\sum_{V(s)=1/u} f(s)\frac{V(t)-V(s)}{(t-s)V'(s)}
       =\sum_{k\ge k_0} F_k(t)u^k,\qquad \deg_t F_k<d.
 \tag{4}
\]
All nodes are large and simple there.
Continuation around zero permutes the terms and the coefficients grow at most polynomially in \(1/|u|\).
This gives the convergent Laurent series in (4).
Substituting \(u=1/V(t)\) near infinity gives \(f(t)\).
The terms \(t^jV(t)^{-k}\) with \(0\le j<d\) have distinct leading powers \(j-dk\) and integral Laurent coefficients with leading coefficient one.
Successive comparison with \(f\) therefore gives \(F_k\in\mathbb Z[t]\) and \(k_0=-\lfloor g/d\rfloor\) for the first nonzero term.
There are infinitely many nonzero terms since otherwise \(f\) would be rational.

Put \(R=\limsup_{k\to\infty}\|F_k\|^{1/k}\), using the maximum absolute coefficient.
Thus \(1\le R<\infty\).
On \(\{|V(t)|>R\}\) the substitution into (4) defines a holomorphic square root of \(D(t)\).
Indeed a bounded component of this set would contradict the maximum principle for \(V\), and the exterior of a large disk lies in a single component.
The identity near infinity therefore holds throughout the set.
The simple zeros of \(D\) give the lower bound in (1).
The interpolation formula permits local continuation across \(|u|=1/R\) except possibly at \(1/u=V(s)\) with \(D(s)V'(s)=0\), since elsewhere the nodes and their square roots are locally holomorphic.
There must be at least one singularity on that circle, proving the upper bound.

Equivalently, \(R\) is the smallest positive \(r\) for which \(f\) extends holomorphically to \(\{|V|>r\}\).
In fact, given such an extension, (4) defines \(L\) on \(0<|u|<1/r\) even at critical fibers.
To see this, take small disjoint circles in the extension domain around the nodes of one fiber and integrate
\[
 \frac{f(s)}{V(s)-1/u}\,\frac{V(t)-V(s)}{t-s}\,\frac{ds}{2\pi i}
\]
around them with positive orientation.
For nearby \(u\) the integral varies holomorphically and gives (4) on simple fibers by residues, proving \(R\le r\).

At a node \(s_0\) over \(u_0\) with \(|u_0|=1/R\) let \(m_0\) be its multiplicity in \(V(s)-1/u_0\).
Factoring off \((s-s_0)^{m_0}\) and taking an analytic \(m_0\)-th root of the remaining unit gives an invertible local coordinate.
Thus the nodes near \(s_0\) have convergent power series in \((1-u/u_0)^{1/m_0}\) on a slit neighborhood, with \(s-s_0\) of order \(1/m_0\).
The corresponding square roots have series in \((1-u/u_0)^{1/(2m_0)}\) with no negative exponents.
The factor \(1/V'(s)\) costs \((m_0-1)/m_0\) in the exponent, and \((V(t)-V(s))/(t-s)\) is polynomial in \(t,s\).
Consequently each coefficient of \(L\) has a convergent expansion in fractional powers with every exponent strictly greater than \(-1\).
These continuations are taken from the interior of the convergence circle, where the interpolation identity can be followed along paths avoiding the finitely many exceptional values.

Let \(b-1\) be the smallest nonintegral exponent with nonzero polynomial coefficient among these expansions on the circle.
Such an exponent exists since integral exponents are nonnegative and some singularity is genuine.
In particular \(b>0\).
Write the distinct locations attaining this exponent as \(u_j=(R\eta_j)^{-1}\), \(1\le j\le q\), with \(|\eta_j|=1\).
There are nonzero polynomials \(p_j\) of degree less than \(d\) such that, in coefficient norm,
\[
        F_k=R^k k^{-b}\left(\sum_{j=1}^q \eta_j^k p_j+o(1)\right).
 \tag{5}
\]

Here is the coefficient argument using [Darboux's method as described by Flajolet and Sedgewick, *Analytic Combinatorics*, Theorem VI.14 and the example on pp. 436–437](../audits/literature/FS09/readme.md#edition).
Choose an integer \(a>b\) and remove the principal part at zero.
At each singularity \(u_*\) on the circle subtract all terms \(p(t)(1-u/u_*)^\gamma\) with nonintegral \(\gamma\le a\).
The branch in each term is analytic inside the convergence disk and normalized to one at zero, with the phase absorbed in its coefficient.
The remaining function has \(a\) continuous derivatives along the circle by the convergent local expansions.
The Cauchy coefficient integral on that circle and \(a\) integrations by parts give \(O(R^k k^{-a})\).
For each subtracted power the coefficient after removing \(u_*^{-k}\) is \((-1)^k\binom{\gamma}{k}\).
Its ratio to the preceding coefficient equals \(1-(\gamma+1)/k\), so multiplication by \(k^{\gamma+1}\) gives a nonzero limiting constant by the convergent product of factors \(1+O(k^{-2})\).
This proves (5) with those constants absorbed into \(p_j\).
If \(R=1\), (5) makes the integral \(F_k\) eventually zero, a contradiction.

<a id="cancellation"></a>
## Two different cancellations

First consider the leading coefficient.
From (4) we obtain
\[
 A_h=\sum_{k=k_0}^h F_k V^{h-k},\qquad
 E_h=V^h f-A_h=\sum_{l\ge1}F_{h+l}V^{-l}
       \quad (|V|>R).
 \tag{6}
\]
For all sufficiently large \(h\) at least one of \(F_{h+1},\ldots,F_{h+q}\) is nonzero.
Indeed, after division by \(R^{h+l}(h+l)^{-b}\) the vector of these \(q\) terms equals \((\eta_j^l)_{1\le l,j\le q}(\eta_j^h p_j)_j+o(1)\).
The fixed Vandermonde matrix is invertible and the input vector has constant positive norm.
For the first such \(l\), the leading power in \(E_h\) is \(t^{-\nu}\), where \(\nu=dl-\deg F_{h+l}\) lies between \(1\) and \(dq\).
Later terms have strictly lower powers.
Using \(4B_h=-E_h(2V^h f-E_h)\) now gives
\[
 \deg B_h=N_h-\nu,\qquad
 \operatorname{lc}B_h=-\tfrac12\operatorname{lc}F_{h+l},\qquad
 |\operatorname{lc}B_h|=O_{D,V}(R^h h^{-b}).
 \tag{7}
\]
This bound allows the first several coefficients of the error to vanish and does not divide by an oscillating leading term.

Next consider cancellation as a function of \(t\).
From any sequence \(h\to\infty\) select a subsequence on which \(\eta_j^h\to\lambda_j\) for each \(j\).
Set \(K_h=R^h h^{-b}\) and
\[
 H(t)=\sum_{j=1}^q\frac{\lambda_j p_j(t)}{1-V(t)/(R\eta_j)} .
 \tag{8}
\]
The denominators are pairwise coprime polynomials of degree \(d\).
Clearing them and reducing modulo each one shows \(H\not\equiv0\), because \(0\ne\lambda_j p_j\) has degree less than \(d\).
In (6), summing (5) first for each fixed distance from \(h\) gives locally uniform convergence along this subsequence,
\[
       A_h/K_h\longrightarrow H\quad (|V|<R),\qquad
       E_h/K_h\longrightarrow -H\quad (|V|>R).
 \tag{9}
\]
Indeed for the interior sum \(k=h-l\ge h/2\) the terms after normalization are bounded on compact subsets by \(C(|V|/R)^l\).
The earlier terms together are \(O(h^{b+1}r^{h/2})\) for any fixed \(r\in(0,1)\) bounding \(|V|/R\) there.
The exterior sum has the geometric majorant \(C(R/|V|)^l\) for \(l\ge1\), giving the negative sign in (9).

<a id="limits"></a>
## Logarithmic averages and zero counts

Inside \(|V|<R\) we get \(B_h/K_h^2\to H^2/4\).
On \(|V|>R\) the identity \(4B_h=-E_h(2V^h f-E_h)\) gives \(B_h/(K_h V^h)\to Hf/2\).
Thus except on \(|V|=R\) and a finite set we have along the chosen subsequence
\[
 \frac1h\log|B_h(t)|\longrightarrow \log R+\log\max(R,|V(t)|).
 \tag{10}
\]
The exceptional level set has planar area zero, since locally away from the finitely many critical points it is an analytic curve.
Its intersection with the real line is finite since \(V\) is real and nonconstant.

The convergence holds in \(L^1\) on compact planar sets and for \(t=2\cos\theta\) with measure \(d\omega\).
In fact (5) and (6) give \(|B_h|\le C^{h+1}\) on each fixed compact set for some \(C\).
Since \(|\operatorname{lc}B_h|\ge1\), the negative part of the normalized logarithm is bounded by the sum of \(h^{-1}\log^-|t-s|\) over the roots \(s\) of \(B_h\), where \(\log^-x=\max(0,-\log x)\).
Each unscaled summand has uniformly bounded \(L^2\) norm for area by integration on the unit disk about \(s\).
On the trace interval factor \(t-s=z^{-1}(z-\alpha)(z-\alpha^{-1})\) with \(\alpha+\alpha^{-1}=s\).
The circle length where \(|z-\alpha|<r\) is \(O(r)\) uniformly for \(0<r<1\), by comparison with the arc within chordal distance \(2r\) of any one such point.
This gives the same uniform \(L^2\) bound for the negative parts of the two logarithms.
Since \(\deg B_h/h\) is bounded, all the normalized logarithms are uniformly integrable.
Every sequence admits a subsequence with the same \(L^1\) limit (10), so the full sequence converges in both senses.
The circle average and (7) prove (2).

For (3), take the distributional Laplacian of (10) in the plane and divide by \(2\pi\).
Indeed \(\Delta\log|t-s|=2\pi\delta_s\), as integration by parts outside the radius \(\varepsilon\) disk about \(s\) gives the boundary flux \(2\pi\) and an error \(O(\varepsilon|\log\varepsilon|)\) against a smooth test function.
By [Jensen's formula](../audits/literature/Hay59/Yin_U001.md#hay59-u001) the nonconstant term in the limit equals
\[
 \int\log|V(t)-Re^{i\theta}|\,d\omega
   =\int\sum_{V(s)=Re^{i\theta}}\log|t-s|\,d\omega.
\]
The roots in the last expression stay bounded and the preceding local integrability estimates justify the testing and integration.
This gives convergence on smooth compactly supported tests, hence on continuous compactly supported tests by uniform approximation.
The limiting mass is \(d=\lim\deg B_h/h\), which gives weak convergence by cutoff outside a disk containing the limit support.
The measure in (3) assigns zero mass to \([-2,2]\), since real points require \(e^{i\theta}=\pm1\).
This proves the exterior count.

<a id="examples"></a>
## Endpoint factors and the order of the limits

For \(V=t-2\), (1) gives \(R=\max_{D(r)=0}|r-2|\), and the limiting zeros are uniform on the circle with that radius about \(2\).
In this linear case the liminf in (2) equals \(I_R\).
Indeed the Vandermonde estimate gives infinitely many \(k\) with \(|F_k|\gg R^k k^{-b}\), and these nonzero constants give \(\operatorname{lc}B_{k-1}=-F_k/2\) in (7).
If just one root attains the largest distance then \(q=1\), and (5) gives the same estimate for all large \(k\), hence a limit.
For \(V=t^2-4\), the only possible addition to the maximum over roots is the critical value of modulus \(4\) at \(0\).
Both choices give \(m((V^h)^\sharp)=0\).

Equations (1) through (3) also hold for multipliers \(W V^h\) with fixed monic \(W\in\mathbb Z[t]\), with \(N_h\) increased by \(\deg W\) and the implicit constants allowed to depend on \(W\).
The multiplier itself now costs \(m(W^\sharp)+h\,m(V^\sharp)\).
Use \(Wf\) in place of \(f\) and \(g+\deg W\) in place of \(g\) in the expansion argument.
The series is still integral and nonrational, and the node expansions acquire only nonnegative extra powers.
The holomorphic extension criterion gives the same \(R\).
Indeed an extension of \(Wf\) can be divided by \(W\) away from its zeros and the quotient there has square \(D\), so any isolated singularities at those zeros are removable.

More generally \(I_R\) has an absolute positive lower bound for every allowed \(V\), even if \(R\) approaches one.
To see this write \(v(z)=V^\sharp(z)\), so \(v(0)=1\) and \(v(e^{i\theta})\in e^{id\theta}\mathbb R\).
Then
\[
 |1+v(e^{i\theta})|\le\max(1,|v(e^{i\theta})|)
                      \sqrt{2+2|\cos(d\theta)|}.
\]
Using \(m(1+v)\ge\log 2\) gives
\[
 I_R\ge\int\log^+|v|\,d\omega\ge
 \log 2-\tfrac12\int\log(2+2|\cos\theta|)\,d\omega>0.
\]
Thus increasing the exponent indefinitely at fixed input forces a linear cost even for a product of several cyclotomic trace factors.
The onset in (2) depends on \(D,V\), in particular through the singular expansions and their separation.
This calculation leaves open the cost at \(h=0\) and for exponents chosen along a varying sequence of records.

## Assessment history

### Decision limits

| Field | Value |
| --- | --- |
| date | 2026-12-29T06:08 |
| status | proved |
| reason | I accept the result with fixed input and fixed multiplier factors. The interpolation and the consecutive coefficient estimate control both types of cancellation, and the proof of convergence of logarithms permits the trace interval average. No uniform onset along record sequences follows. |

| Relation | Target | Scope |
| --- | --- | --- |
| support | [Origin](#origin) | Fixed factors and comparison with varying records. |
| statement | [Cost](#cost) | All input hypotheses, integrality, nonvanishing, degree, (1)–(3) and exterior count. |
| argument | [Expansion](#expansion) | Interpolation, integral expansion, both radius bounds, extension criterion, fractional powers, (5) and strict radius. |
| argument | [Cancellation](#cancellation) | Equations (6)–(9), tied phases, bounded degree loss and both locally uniform limits. |
| argument | [Limits](#limits) | Equation (10), both integrability arguments, circle mean, Laplacian, weak convergence and interval mass. |
| argument | [Examples](#examples) | Endpoint cases, scalar equality and limit, fixed prefactor, multiplier measure, absolute bound and order of limits. |
| dependency | [Records](Yin_C_G0933_v35.md#records) | Strict minima, reciprocity threshold, degree descent and the conditional sequence. |
| dependency | [Power traces](Yin_C_G0966_v1.md#statement) | Trace lift, root cost and admissible second and fourth powers. |
| dependency | [Trace congruence](Yin_C_G0966_v1.md#trace) | Descent modulo four and selection of the monic square root. |
| dependency | [Mahler measure](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Probability convention, total logarithm, integrability and root formula. |
| dependency | [Jensen's formula](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Centered formula (1.2), nonzero center and zeros on the circle. |
| support | [Darboux attribution](../audits/literature/FS09/readme.md#edition) | Edition and scope of the method attribution. |
| review | [R2593](../audits/reviews/Yin_R_G2593_v1.md#finding) | Isolated independent review of the asymptotics, leading coefficient estimate, limiting zeros and extensions to fixed additional factors. |

## Current assessment

[Selected decision](#decision-limits)
