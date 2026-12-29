---
author: Yin
---

# Odd numbers of interior roots force a cost proportional to the order of contact

<a id="origin"></a>
## Multipliers chosen after the input

I developed this comparison as a research delegate for Sheng Yin on 29 December 2026 UTC for [S53](../strategies/Yin_S_G0053.md#remainder) under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The [Wronskian estimate](Yin_C_G0966_v1.md#wronskian) bounds the joint height by the costs of a multiplier and its remainder.
Here an odd number of branch points inside a contour forces the quotient of the two polynomial entries to wind around zero.
This gives a lower bound increasing linearly in the degree of an arbitrary multiplier, with an explicit coefficient depending on the input.
A second estimate counts the depths of distinct zeros and poles directly.
For the second and fourth powers, circles about zero detect the real exterior roots even in the presence of arbitrarily many nonreal exterior roots.

<a id="statement"></a>
## Two quantities computed from the roots

Use the [trace notation of C966 v1](Yin_C_G0966_v1.md#statement).
Thus \(P\) has degree \(2g\), is monic, integral, irreducible and reciprocal, and has \(0<\mu=m(P)\le1\).
Every positive power of a root preserves degree.
Write \(S=P_2P_4=(Q_2Q_4)^\sharp\), where \(H^\sharp(z)=z^{\deg H}H(z+z^{-1})\).
For any nonzero \(U\in\mathbb C[X]\) put
\[
 N=g+\deg U,\qquad A=[U\sqrt{Q_2Q_4}]_{\infty,+},\qquad
 B=(A^2-Q_2Q_4U^2)/4,\qquad
 \rho(H)=m(H^\sharp)-\log|\operatorname{lc}H| .
\]
The square root starts with \(X^g\).
We allow arbitrary coefficients since the estimates below are invariant under scaling \(U\).
As in [the trace construction](Yin_C_G0966_v1.md#trace), \(A\) has degree \(N\) and \(B\ne0\) has degree less than \(N\).
These degree assertions use only the expansion at infinity and the fact that \(Q_2Q_4\) is nonsquare.

For each open disk root \(x\) of \(S\) let \(t_x=1-|x|\) and let \(\Delta_x\) be its distance to the nearest other open disk root, taking \(\Delta_x=1\) if there is none.
Set
\[
 J(S)=\max_x\frac{t_x^2}{1+\log^+(t_x/\Delta_x)} .
\]
The maximum is positive since \(S\) is squarefree, reciprocal and of measure \(6\mu>0\).
For \(\mu\le1/4\) list the logarithms of the moduli of the **real** exterior roots of \(P\) as \(\beta_1>\cdots>\beta_k>0\).
The moduli are distinct since opposite roots would coincide after squaring.
Put
\[
 E(P)=\sum_{j=1}^k(-1)^{j-1}\beta_j^2,\qquad
 L(P)=\max\{J(S),E(P)\}.
\]
An empty list gives \(E(P)=0\).
For \(1/4<\mu\le1\) use \(L(P)=J(S)\) alone.

With absolute positive constants \(c,C\) we obtain
\[
 \boxed{\quad \rho(B)+\rho(U)\ \ge\ cN L(P)-C .\quad}                 \tag{1}
\]
We can also bound the cost of the roots of \(A\) and \(U\) directly.
Let \(\mathcal Z\) consist of all distinct zeros and poles of the reduced quotient
\[
                  R=\frac{(A^\sharp)^2}{S(U^\sharp)^2}
\]
in the open unit disk.
Then
\[
 \boxed{\quad \rho(A)+\rho(U)+6\mu
   \ \ge\ \sum_{w\in\mathcal Z}\log(1/|w|)
   \ \ge\ cN L(P)-C\frac{\log^2(2N)}N .\quad}                       \tag{2}
\]
In particular (1) holds for every degree and every choice of roots of the multiplier, even if some roots are shared with \(S\) after lifting.

<a id="contours"></a>
## A set of circles with odd winding

For this step take any complex polynomials \(S,a,M\) with \(S(0)=1\) and \(a(0)^2=M(0)^2\ne0\).
Put
\[
 F=SM^2,\quad R=a^2/F,\quad b=\operatorname{ord}_0(R-1),\quad
 D=2\deg a+\deg F
\]
and assume \(b<\infty\), so \(1\le b\le D\).
Write \(\mathcal Z\) for the distinct open disk zeros and poles of \(R\).
Use probability arclength \(d\omega\), natural logarithms and
\[
 \delta(G)=m(G)-\log|G(0)|,\qquad
 H=\int\log\max(|a|^2,|F|)\,d\omega-2\log|M(0)|
   =\delta(F)+\int\log^+|R|\,d\omega .
\]
Here \(G(0)\ne0\), so \(\delta(G)\) is the sum of open disk root depths \(\log(1/|w|)\) with multiplicity by the [circle formula](Yin_C_G0345_v956.md#statement) after normalization at zero.

Fix a center \(v\in\mathbb C\), \(0<t\le1/4\) and a measurable set \(I\subset(0,\infty)\) of length \(\ell>0\).
Suppose that for every \(r\in I\) the circle \(|z-v|=r\) lies in
\[
                        t\le 1-|z|\le 8t
\]
and surrounds an odd number of zeros of \(S\), counted with multiplicity.
We discard the finitely many radii through roots of the given polynomials.
The interior disk is contained in \(|z|\le1-t\).
Define
\[
 K=1+\log^+(t/\ell),\qquad
 W_t=\sum_{w\in\mathcal Z}\min\left(\frac{1-|w|}{t},\frac{t}{1-|w|}\right).
\]
We claim that
\[
       H\ge c\,bt^2/K,\qquad
       bt\ge C\log(2D)\quad\Longrightarrow\quad W_t\ge c\,bt/K .    \tag{3}
\]
The second assertion also bounds the number of distinct points from below since each summand is at most one.
Moreover \(tW_t\le\sum_{w\in\mathcal Z}\log(1/|w|)\).

For \(w\) in the disk let
\[
 G_w(z)=\log\left|\frac{1-\bar w z}{z-w}\right|
       =\tfrac12\log\left(1+\frac{(1-|z|^2)(1-|w|^2)}{|z-w|^2}\right).
\]
For \(u=1-|w|\) we have
\[
 \frac1\ell\int_I\sup_{|z-v|=r}G_w(z)\,dr
                   \le C K\min(u/t,t/u).                            \tag{4}
\]
Indeed for \(u<t/2\) the distance \(|z-w|\) is at least \(t/2\), and for \(u>16t\) it is at least \(u/2\).
These cases follow from \(\log(1+x)\le x\).
Otherwise the minimum on the right is at least \(1/16\), and the supremum is bounded by
\[
           C+\log^+\!\left(\frac{t}{|r-|v-w||}\right).
\]
The logarithm has superlevel sets at height \(s>0\) of length at most \(\min(\ell,2t e^{-s})\) in \(I\).
Integration in \(s\) proves (4).

On each remaining circle the change of argument of \(R\) divided by \(2\pi\) is odd.
Indeed every linear factor inside contributes its signed order and the orders from \(a^2/M^2\) are even.
Thus somewhere on the circle \(|R-1|\ge1\), since the open disk of radius one about one admits a continuous argument.
Use [the disk Poisson estimate](Yin_C_G0345_v956.md#radial) on \((a^2-F)/z^b\) and the exact formula there for \(F\).
The Poisson kernel is bounded by \(2/t\) on the given circles, and the constant \(\log 2\) in \(\log|R-1|\le\log 2+\log^+|R|\) has constant extension.
Consequently
\[
 \log|R(z)-1|\le -bt+\log 2+
       \frac2t\int\log^+|R|\,d\omega+\sum_{F(w)=0,\ |w|<1}G_w(z),
\]
where the sum uses multiplicities.
Take the supremum on each circle and average over \(I\).
By (4) and \(\min(u/t,t/u)\le t^{-1}\log(1/|w|)\) this gives \(bt\le\log 2+CKH/t\).
If \(bt\le2\log 2\), one surrounded root of \(S\) already gives \(H\ge\delta(F)\ge t\).
These alternatives prove the first bound of (3).

For the second bound put \(Y=R'/R\) and
\[
                W(z)=\prod_{w\in\mathcal Z}\frac{z-w}{1-\bar w z}.
\]
Each pole of \(Y\) is simple and its residue is the corresponding signed order of \(R\).
The sum of the absolute residues over all finite poles is at most \(D\).
On \(|z|\le1-t/2\), each term of the partial fraction expansion of \(Y\), after multiplication by \(W\), is bounded by \(2/t\) times the absolute residue.
For an interior pole use its factor in \(W\) to cancel the denominator, leaving \(|1-\bar w z|\ge t/2\), and for all other poles use \(|z-w|\ge t/2\).
The remaining factors have modulus at most one, and \(Y\) has no polynomial part by logarithmic differentiation.
Since \(WY\) is holomorphic in the disk and vanishes to order \(b-1\) at zero, the maximum principle on that smaller disk gives
\[
 |WY(z)|\le \frac{2D}{t}\left(\frac{1-t}{1-t/2}\right)^{b-1}
          \le\frac{2D}{t}\exp(-(b-1)t/2)
            \qquad(|z|\le1-t).
\]
The integral of \(Y\,dz/(2\pi i)\) around each circle is an odd integer.
Its radius is at most one, so \(\sup |Y|\ge1\) there.
Taking logarithms, using \(-\log|W|=\sum_{w\in\mathcal Z}G_w\) and applying (4) gives
\[
               (b-1)t/2\le\log(2D/t)+CK W_t .
\]
When \(bt\ge C_0\log(2D)\) for a sufficiently large absolute \(C_0\), we have \(1/t\le b\le D\) and the logarithmic term is at most \(2\log(2D)\).
This proves (3).

<a id="real"></a>
## Recovering odd counts before squaring

Return to \(S=P_2P_4\) and keep the general \(a,M,b,D,H,\mathcal Z\) of (3).
Write \(V=\sum_{w\in\mathcal Z}\log(1/|w|)\).
For an individual disk root \(x\) of \(S\), use \(v=x,\ t=t_x/4\) and \(0<r<\min(t_x/4,\Delta_x/2)\).
The depths \(1-|z|\) on these circles are between \(3t\) and \(5t\), and the enclosed root is simple.
Here \(K\le1+\log^+(t_x/\Delta_x)\).
It follows from (3) that
\[
             bJ(S)\ll H,\qquad bJ(S)\ll V+\log^2(2D)/b .           \tag{5}
\]
For the second estimate, when the threshold in (3) fails use \(bt_x^2\ll\log^2(2D)/b\).

Suppose now that \(\mu\le1/4\).
For \(s>0\) define the indicators
\[
 f(s)=\#\{j:\beta_j>s\}\pmod 2,\qquad
 q(s)=\#\{x:S(x)=0,\ |x|<e^{-4s}\}\pmod 2
\]
with values zero or one.
Reciprocity identifies the roots counted for \(P_4\) with exterior roots of \(P\) of modulus greater than \(e^s\), and those for \(P_2\) with exterior roots of modulus greater than \(e^{2s}\).
Nonreal roots occur in conjugate pairs before powering.
Hence \(q(s)\equiv f(s)+f(2s)\pmod 2\), and both functions vanish for \(s\ge\mu\).

For \(T>0\) let \(\eta_q(T)=T^{-1}\int_T^{2T} q(s)\,ds\) and define \(\eta_f\) in the same way.
If \(\eta_q(T)>0\) then \(T<\mu\) and we may use the radii \(r=e^{-4s}\) with \(s\in[T,2T]\) and \(q(s)=1\) in (3), taking \(v=0,\ t=T\).
In fact \(s<\mu\le1/4\) on this set, so
\[
      2T\le 2s\le1-e^{-4s}\le4s\le8T,\qquad
      \ell\ge4e^{-1}T\eta_q(T).
\]
In particular \(K\le1+\log(1/\eta_q(T))\).
Using \(TW_T\le V\) for the second estimate, (3) gives
\[
 \eta_q(T)\le C\exp(-c b T^2/H),\qquad
 bT\ge C_0\log(2D)\ \Longrightarrow\
            \eta_q(T)\le C\exp(-c b T^2/V).                         \tag{6}
\]
Both denominators are positive since \(S\) has a disk root and its order in \(R\) is odd.
The bounds hold trivially for empty sets.

Iteration of the parity identity gives \(f(s)\le\sum_{i\ge0}q(2^i s)\), with a finite sum at each \(s>0\).
Substituting \(u=2^i s\) in each integral yields
\[
                       \eta_f(T)\le\sum_{i\ge0}\eta_q(2^iT).
\]
Thus (6) also holds for \(\eta_f\), with changed absolute constants and the same threshold.
Indeed for \(y\ge1\) the series \(\sum_{i\ge0}e^{-4^iy}\) is at most \(e^{-y}/(1-e^{-1})\), and for \(y<1\) use \(\eta_f(T)\le1\).
Here \(y\) is the relevant positive exponent \(cbT^2/H\) or \(cbT^2/V\), and the threshold for \(V\) remains valid at all larger scales.

Finally \(E(P)=2\int_0^\infty s f(s)\,ds\) by integrating on the successive intervals with odd counts.
On a dyadic interval \([T,2T]\) the contribution is at most \(4T^2\eta_f(T)\).
For either \(X=H\) or \(X=V\), summing \(T^2\exp(-cbT^2/X)\) over \(T=2^j,\ j\in\mathbb Z\), costs \(O(X/b)\).
Below \(\sqrt{X/b}\) this follows by geometric summation and above it by the convergence of \(\sum_{j\ge0}4^j\exp(-c4^j)\).
For \(X=V\) the omitted intervals with \(bT<C_0\log(2D)\) contribute \(O(\log^2(2D)/b^2)\) by the trivial bound.
Together with (5) this proves
\[
             bL(P)\ll H,\qquad bL(P)\ll V+\log^2(2D)/b .           \tag{7}
\]

<a id="consequences"></a>
## Consequences for the remainder

Take \(a=A^\sharp\) and \(M=U^\sharp\).
By [the trace identity](Yin_C_G0966_v1.md#trace) we have \(b=2N-\deg B>N\), \(D=8N\) and \((a^2-SM^2)/4=z^b B^\sharp\).
Apply [C966 v1, (3)](Yin_C_G0966_v1.md#wronskian) to \(a/M(0)\) and \(M/M(0)\), with the original \(S\).
The degree parameter there is \(4N\), so its ratio to \(b\) is less than four.
The normalized height is \(H\), the multiplier measure is \(\rho(U)\) and the error contributes \(\rho(B)\).
Since \(m(S)=6\mu\le6\), dropping the nonnegative Wronskian term gives
\[
                 H/2\le \rho(B)+\rho(U)+O(1).
\]
Equation (7) now gives (1).
Every point of \(\mathcal Z\) is a root of \(aMS\), so \(V\le\delta(a)+\delta(M)+m(S)\), which proves (2).

For a fixed input (1) forces linear growth with \(\deg U\) even if all the zeros of \(U\) lie in \([-2,2]\).
For a varying input with just one real exterior root of logarithmic modulus \(\beta\) and \(\mu\le1/4\), we obtain a lower bound \(cN\beta^2-C\), regardless of the other nonreal roots.
In particular on a hypothetical sequence of [shrinking strict records](Yin_C_G0933_v35.md#records) of Salem type we have \(\beta=\mu\).
By [C933 v186, (1)](Yin_C_G0933_v186.md#statement), \(\log(4g)+2\mu\gg\mu^{-1/3}\) there.
Hence \(N\mu^2\) grows faster than every fixed power of \(1/\mu\) uniformly over the multipliers.
Any proposed upper bound for the cost on general records must account for this loss or exclude these inputs.
When there are no real exterior roots the radial bound vanishes, and very shallow or closely spaced disk roots can also make \(J(S)\) small.
Neither estimate provides an upper bound or rules out shrinking records.

## Assessment history

### Decision winding

| Field | Value |
| --- | --- |
| date | 2026-12-29T06:16 |
| status | proved |
| reason | I accept the bounds from odd winding and the logarithmic derivative. The independent reading checked the current circle and Poisson formulas directly in view of the prose changes recorded in C345 v956. The Salem conclusion assumes a shrinking sequence of those inputs. |

| Relation | Target | Scope |
| --- | --- | --- |
| support | [Origin](#origin) | Opening comparison, scope of both estimates and provenance links. |
| statement | [Statement](#statement) | All input hypotheses, scales, distinct points, complex multipliers and both bounds. |
| argument | [Contours](#contours) | General polynomials, arbitrary measurable radii, cancellation, winding, Green averages and (3)–(4). |
| argument | [Real roots](#real) | Individual circles, parity recovery, thresholds, dyadic sums and (5)–(7). |
| argument | [Consequences](#consequences) | Normalization, both inequalities, fixed inputs, single real root and conditional record growth. |
| dependency | [Trace notation](Yin_C_G0966_v1.md#statement) | Power polynomials, trace lift, measures, root costs and truncation. |
| dependency | [Trace identity](Yin_C_G0966_v1.md#trace) | Degree and nonvanishing argument, lifted identity and order for complex multipliers. |
| dependency | [Wronskian](Yin_C_G0966_v1.md#wronskian) | Comparison in the opening and (3) with normalized complex entries, unrestricted common factors and degree ratio. |
| dependency | [Circle formula](Yin_C_G0345_v956.md#statement) | Normalization, multiplicities and joint height identity only. |
| dependency | [Poisson extension](Yin_C_G0345_v956.md#radial) | Formula (5), sign, kernel normalization and polynomial upper bound. |
| dependency | [Strict records](Yin_C_G0933_v35.md#records) | Strict minimum, eventual reciprocity and all-power degree preservation. |
| dependency | [Determinant bound](Yin_C_G0933_v186.md#statement) | Both sides of (1) on shrinking sequences of degree twice the trace degree. |
| review | [R2595](../audits/reviews/Yin_R_G2595_v1.md#finding) | Independent review of (1) through (7), their use on trace data and the conditional rate on Salem records. |

## Current assessment

[Selected decision](#decision-winding)
