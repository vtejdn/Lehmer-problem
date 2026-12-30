---
author: Yin
---

# Independent review of the joint height estimate for real reciprocal kernels

## Finding

At 2026-12-30T10:04 UTC I found no mathematical gap in the [statement of C999 v1](../../claims/Yin_C_G0999_v1.md#statement), its full proof of (2) through (4) or the stated limits.
I reviewed the entire working file with SHA-256 `B5B0AE29F6DFF0896D39B121FF6E79408EEA8634EC9552689DFEEF499A37B0A7`.
Sheng Yin is the human record author.
I worked as a delegated Codex reviewer in a fresh isolated context and took no part in developing the proof.
I received the fixed input, the scope of the common question and specific checks to make, without development dialogue, a defense or a prior verdict on the candidate.
I formed my initial findings from the proof and the mathematical passages of its inputs with assessment histories withheld.
I then checked the relevant decisions, earlier findings, source evidence and the scope of the common contract.
This finding covers the intermediate claim only.

### The two compressed levels

Conjugate pairs contribute constant one, so the constant term forces even multiplicity at $1$ and the even degree then gives even multiplicity at $-1$.
These endpoints give parameters $4$ and $0$, respectively.
Division by $K_0$ preserves the order of vanishing at zero, as does substitution of $y=z+O(z^2)$.
The separation forces $T>0$ and $k\ge1$.
The coefficient of index $l\le k$ in the reversed normalized derivative acquires the factor $(n-l)_{n-k}/(n)_{n-k}=(k)_l/(n)_l$.
Zeros at $w=0$ in the differentiated polynomial account for the missing degrees in $y$.
The first coefficient of $G_k$ is nonzero and (5) gives a common positive degree $m$.

For either level $b=0$ or $b=-(1-\lambda)/\lambda$, write the ordered roots of $G_k-b$ as $u_i$.
Rolle's theorem places the $i$th ordered root of $G_k'$ in $[u_i,u_{i+1}]$, with a root of multiplicity $q$ supplying $q-1$ copies in the derivative.
At that critical point $(-1)^i(G_k-b)\ge0$ since $G_k(0)-b>0$.
Two consecutive coincident critical points would force equality for both distinct levels.
For a strictly intermediate level all signs are strict, the value at $1/4$ is above the level and the last sign at infinity is $(-1)^m$.
This gives exactly $m$ real roots, including the linear case by the two outer signs.
The original two levels already allow multiple roots and the endpoint $1/4$.
Every interpolation therefore lifts to a monic kernel of degree $2k$.

### Uniform bounds before root counting

In the segment estimate the real projection gives $\log|1-cs|$ with $0\le c\le2$ after normalizing the larger endpoint.
For $1<c\le2$ the correction to $-1$ is $(c-1)\log(c-1)/c\ge-1/e$, and for $c\le1$ the integral is at least $-1$.
On the lifted segment the circle means vanish and the positive part is bounded for each fixed input.
Tonelli's theorem applied to each part justifies averaging, including common circle zeros.
Removing $(1+z)^{2k}$ costs zero in the mean.
The identity $F_k-\lambda G_k=1-\lambda$ gives (6).

For a circle root $e^{i\phi}$ the Poisson average at radius $r$ replaces $\log|1-e^{i(\theta-\phi)}|$ by $\log|1-r e^{i(\theta-\phi)}|$.
The Fourier multiplier $r^{|j|}$ works for every $0<r<1$, and radial approximation at the boundary is dominated by a constant plus the absolute logarithm of angular distance.
This also justifies subtraction for the denominator at $-1$.
At $-r$ the maximum kernel value is $(1+r)/(1-r)=\sqrt{1+4s}$.
The chord bound on $[0,4]$ at $s=1$ gives the stated linear lower bound in $T$.
The separation $(1-\lambda)T\ge\delta$ gives an upper bound growing only logarithmically in $T$.
Thus $T\le U(\alpha,\delta)$ and both weights are at least $\delta/U$.

At $s=l^2$ the bound is now $O_{\alpha,\delta}(l)$ for the logarithm.
Nonnegativity of the terms and $(n)_l/(k)_l\le(e/\alpha)^l$ give (7) through $k$ for $G$ and hence for $F$ by $e_l(x)=\lambda e_l(t)$.
In the induction for log concavity the mixed coefficient is $a_ja_{j-1}-a_{j-2}a_{j+1}\ge0$ by decreasing ratios on the positive support.
The positive support is an initial interval since the parameters are nonnegative.
Hence $e_l^{1/l}\le e_k^{1/k}$ for $l>k$, and $k\ge\alpha l$ supplies the uniform extension.
For $S=cn^2\ge1$ and $Cc/\alpha^2\le1/4$, all three tails in (8) are bounded by a constant times $n^2\sum_{l>k}4^{-l}$.
The exponential decay is uniform since $k\ge\alpha n$.

### Real roots and the negative axis

The lower bounds for the weights permit a single $w_0>0$ throughout.
A root of $F$ through $S$ has $G=-a+O(e^{-c_1n}/\lambda)<-a/2$ for large $n$.
Strict concavity of $\log|G|$ on a negative interval makes this sublevel set connected there whenever it is nonempty.
At a zero of $F'$ in the indicated intersection, $|G'|\le e^{-c_1n}/\lambda$.
One $t_i\ge\delta/n$ gives a positive term at least $(a/2)(S+n/\delta)^{-2}$ in $G''$, and the negative term is exponentially small.
Thus $F''=\lambda G''+\mathcal E''>0$ there.
Two upward crossings of $F'$ would require another zero between them without an upward crossing.
Rolle's theorem therefore permits at most two roots of $F$ with multiplicities, even if a double root occurs at the counting endpoint.

In the closure of each visited negative interval, $G$ attains $-w$ before the first counted root of $F$ and again after the last if a later interval is visited.
For $w=0$ adjacent intervals sharing a zero of $G$ give two counts because the sign persists across the zero.
The count includes a possible left endpoint at $1/4$ and requires no final exit from an unbounded interval.
This proves (9) at every cutoff.
Integration with weight $1/(2Y^{3/2})$ costs at most $2+n/\sqrt S$ in passing from the real roots of $L_w$ to those of $F$.

Every factor of $G$ has modulus at least one in the closed left half-plane, which excludes all roots of $L_w$ there.
Thus $|1+s/\zeta|^2\ge1+s^2/|\zeta|^2$ for each nonreal root.
The unit constant terms give the exact real contribution $c_2/\sqrt{r'}$ and a lower bound $c_3/\sqrt{|\zeta|}$ per nonreal root after scaling.
Both integrals converge at zero by the linear and quadratic bounds and at infinity by logarithmic growth.
Since $1\le L_w(-s)\le G(-s)$, the upper comparison with $\log F(-s)$ costs at most $2T$ below one and $2\log(2/\lambda)$ from one to $S$.
Above $S$ the integral of the upper bound is $(2\log G(-S)+4n)/\sqrt S$.
Indeed each factor grows by at most $s/S$, and (7) gives $\log G(-S)=O(n)$ by maximizing $l\log^+(CS/l^2)$.
Consequently (11) and the upper bound for the real sum of $F$ cancel the real sum of $L_w$ and prove (10).
For bounded $n$ the integral for $G$ itself is $c_2\sum_i\sqrt{t_i}\le2c_2 n$.

### Lifting and phase integration

A real root $r'\ge1/4$ lifts with parameter $1/r'\le4$, including a double root at $1$ for equality.
A missing degree gives a double root at $-1$.
For a nonreal root the two lifted moduli are $R$ and $R^{-1}$ with $R\ge1$.
The inequality $2\sinh(x/2)\ge x$ for $x=\log R\ge0$ and the reverse triangle inequality give $\log R\le\sqrt R-1/\sqrt R\le|\zeta|^{-1/2}$.
The leading coefficient adds $\log(1+w)$ to the total measure in (12).
The second segment average is justified by bounded positive parts and nonnegative means, and subtracting the endpoints recovers $w_0 K_0$ with a factor of at most two in the maximum.
This proves (2).

The phase mean for fixed $z$ is $\log\max(|U(z)|,|V(z)|)$ by Jensen's formula, including equal nonzero moduli.
This function is integrable since it dominates $\log|U|$ and is bounded above.
The positive part on the product is bounded, so the negative part is integrable as well.
Common zeros and a possible phase giving the zero polynomial lie in null sets.
For almost every phase the complex multiplier $K_0+e^{it}K_2$ and the output $R+e^{it}B_2$ are nonzero.
The unsigned binomial convention gives this output coefficient by coefficient.
Averaging the logarithmic multiplier inequality now proves (3) for arbitrary monic $R$ of degree $N$.

### The arithmetic implication

For bounded $N$, the coefficient bound $e\binom{d}{l}$ for $P$ of degree $d\le N$ leaves finitely many positive measures.
For $N\ge2j_0$ the binomial ratio in the proof of (13) comes from $\binom{N-2l}{j-l}/\binom Nj$.
For $l\ge2$ the union bound on pairs of repeated positions costs at most $4\binom l2 T^{l-1}$ in $T^l-l!e_l$.
With $T\le2N$, the resulting error $O_{j_0}(T^{l-1}/N^l)$ and the ratio error $O_{j_0}(T^l/N^{l+1})$ are both $O_{j_0}(T/N^2)$.
The linear term is exact.
This retains the factor $1-a$ even arbitrarily near one.

The common constant one makes the dependence affine, and any two distinct outputs are independent.
A new output has $a<1$ since $T=0$ forces $K=K_0$.
As $r_1\ne0$, the first coefficient is a nonconstant affine coordinate and all three first coefficients are distinct integers.
The order $a_2<a_1<1$ gives the displayed rational $\lambda$ and (14).
Since $B_1-\lambda B_2=(1-\lambda)R$ and $P$ is monic, divisibility by $P$ is equivalent for the two integral outputs.
At the occupied even index division by $1-a_i$ in (13) leaves errors $O_{j_0}(1/N)$.
The derivative of $p_j$ is at least one on $[0,1]$ and at least $1/4$ on $[-1,0]$ by the signs of both nonconstant numerator terms.
Thus $1/|r_1|\le a_1-a_2\ll_{j_0}1/N$.

Reciprocity permits the indicated product over the roots, and $m(R)=\mu\le1$ bounds every root modulus by $e$.
Changing the sign of the variable preserves occupancy.
In the logarithmic derivative recurrence the previous inequalities bound $r_{j-i}/r_{j-1}$ by $(2\alpha/c_0)^{i-1}$ after the sign choice.
The chosen geometric sum makes the total error at most $c_0 N r_{j-1}/2$, proving positivity by induction.
For large $N=2n$, $\alpha n\le\lfloor\alpha N\rfloor\le n$.
Division at those occupied indices gives (1), and $|r_1|\le eN$ gives separation at least $e^{-1}$.
Thus (3) and $m(R)\le1$ bound $h(R,B_2)$ solely in terms of $j_0$.

For C147 v304 (2) the numerator is $B_2$, the denominator is $R$, the row change is the identity and $H=h(R,B_2)$.
Distinct monic polynomials give a nonconstant quotient and both inputs are integral.
The denominator has measure $\mu$.
Irreducibility in characteristic zero and positive measure give simple nonzero nontorsion roots of $P$, and $P\nmid B_2$ prevents cancellation at any of them.
All remaining denominator roots are torsion regardless of their multiplicities.
Hence the entire primitive order-one pole polynomial is $P$, giving $\mu\gg e^{-24H}\gg_{j_0}1$.
If both outputs contain $P$, their measures are at most $\mu$ by the kernel inequality, so neither integral output can contain $P^2$.
Common division then removes every copy of $P$.
Consequently along shrinking inputs retaining such a root with $r_1\ne0$, every fixed bound on the first occupied positive even index eventually fails.
The equality $p_3(-1)=p_3(0)$ confirms the limitation at odd indices.
The argument leaves $r_1=0$ and unbounded first even indices open.

### Input evidence and limits

I checked the selected decisions of [C992 v3](../../claims/Yin_C_G0992_v3.md#decision-positive-density-of-surviving-points) and [C147 v304](../../claims/Yin_C_G0147_v304.md#decision-bounded-pole-models) at the interfaces used above.
Their mathematical bodies before the assessment histories, with a single final line feed, match the hashes in R2832 and R2547 respectively.
I checked the radial identity directly and relied on the reviewed pole estimate for the whole order class.
I did not reaudit the full chain behind the pole estimate.

I found the local source evidence adequate for these uses.
Den09 U001 records Jensen's formula with probability arclength, natural logarithms and the leading coefficient in the arXiv v1 conventions.
The caution there about absolute Weil height does not affect the total measure used here.
I accepted the de Bruijn and Springer inequality from the retained inspection of Pritsker's 2008 chapter, printed pages 255–256, formula (1.1) and Theorem 1.1 (1.2), together with the coefficient calculation in L461.
The inspection covers complex coefficients and degrees at most $N$.
Pri08 has no local PDF, and I relied on the recorded reading of the original text.
I did not recheck the original source proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0999_v1.md#origin) | I checked the measure bound for kernel outputs and the role of the proposed initial congruence. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0999_v1.md#statement) | I checked the definitions and all quantifiers of (1) through (3), including dependence on both parameters. |
| [Finding](#finding) | [Integral outputs](../../claims/Yin_C_G0999_v1.md#integer) | I checked (4), interchange of the entries and the consequence for a surviving root with arbitrary cyclotomic padding. |
| [Finding](#finding) | [Compression](../../claims/Yin_C_G0999_v1.md#reduction) | I checked the trace derivative, vanishing parameters and all levels including repeated roots. |
| [Finding](#finding) | [Negative ray](../../claims/Yin_C_G0999_v1.md#compressed) | I checked the segment mean, (6), the Poisson estimate and uniform bounds for the sum and both weights. |
| [Finding](#finding) | [Coefficients](../../claims/Yin_C_G0999_v1.md#coefficients) | I checked (7) for every index and (8) through two derivatives on the full disk. |
| [Finding](#finding) | [Two levels](../../claims/Yin_C_G0999_v1.md#levels) | I checked the curvature argument and (9) with multiplicities and shared endpoints. |
| [Finding](#finding) | [Nonreal roots](../../claims/Yin_C_G0999_v1.md#complex) | I checked the real sums, negative-axis integrals and uniform tail in (10) and (11). |
| [Finding](#finding) | [Joint height](../../claims/Yin_C_G0999_v1.md#height) | I checked the lifted factors, (12), both averages and the transfer by composition. |
| [Finding](#finding) | [Fixed index](../../claims/Yin_C_G0999_v1.md#index) | I checked the finite case, uniform expansion, affine separation and lower bound for the first coefficient. |
| [Finding](#finding) | [Occupied interval](../../claims/Yin_C_G0999_v1.md#occupancy) | I checked the recurrence, the cutoff, both hypotheses of (1) and the pole application. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0999_v1.md#limits) | I checked the odd-index example and the scope of the remaining cases. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I used the one-variable Jensen formula including circle roots and arbitrary leading coefficients. |
| [Finding](#finding) | [Den09 evidence](../literature/Den09/Yin_U001.md#source-and-inspection) | I checked the edition and inspection scope for Section 1 of the preprint. |
| [Finding](#finding) | [Kernels](../../claims/Yin_C_G0917_v193.md#operators) | I checked the real reciprocal class and the unsigned composition in (2). |
| [Finding](#finding) | [Poisson average](../../claims/Yin_C_G0992_v3.md#poisson) | I checked the circle-root case of the convolution preceding (6) at every interior radius. |
| [Finding](#finding) | [Boundary limit](../../claims/Yin_C_G0345_v933.md#sampling) | I checked the damping and radial domination used through C992 v3. |
| [Finding](#finding) | [R2832](Yin_R_G2832_v1.md#finding) | I checked the earlier coverage of the circle-root formula and its boundary limit. |
| [Finding](#finding) | [Pri08](../literature/Pri08/readme.md#composition) | I checked the retained text inspection of the complex multiplier inequality and the division by the binomial coefficient. |
| [Finding](#finding) | [L461 source](../../ledger/Yin_L_G0461_v1.md#sources-and-scope) | I checked the chapter attribution, exact pages and limits of proof inspection. |
| [Finding](#finding) | [L461 multiplier](../../ledger/Yin_L_G0461_v1.md#finite-free-contractive-kernels) | I checked the unsigned coefficient normalization and the product inequality before the signed conversion. |
| [Finding](#finding) | [Pole estimate](../../claims/Yin_C_G0147_v304.md#models) | I checked (2) for the identity row change, denominator of measure at most one and the complete simple nontorsion pole class. |
| [Finding](#finding) | [R2547](Yin_R_G2547_v1.md#finding) | I used the independent coverage of common factors, complete order classes and the exponent in (2). |
| [Finding](#finding) | [Common question](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the normalization and the restricted implication with the unrestricted question for context only. |
