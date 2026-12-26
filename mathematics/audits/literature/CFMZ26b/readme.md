# CFMZ26b source inspection

The [source contents](../../../literature/contents/CFMZ26b/arxiv-v1.html.md) locate the complete supplied contents.

[CFMZ26b-U001](Yin_U001.md#cfmz26b-u001) checks the exact P1 parameter, merged finite Shannon-entropy convention and the useful entropy-order direction.
Its inspection is selected statement/applicability reading, without acceptance of the whole proof or the numerical appendices.

<a id="v2"></a>
## Unaudited discovery overview of arXiv v2 (Yin)

Cheng, Fang, Ma and Zhang's [public preprint arXiv:2610.12072v2](../../../literature/pdf/CFMZ26b--arxiv-v2.pdf) is dated 9 October 2026.
The [searchable Contents](../../../literature/contents/CFMZ26b/arxiv-v2.pdf.md) link the corresponding PDF pages.
The [earlier inspection](Yin_U001.md#cfmz26b-u001) concerns v1 alone.
This overview covers the abstract, introduction, statements and selected proof steps in §§2–6, with rendered checks of formulas and appendix locations.
The proofs and dependencies remain unaudited here.
The companion materials were not inspected and the verification programs were not run.

### Bernoulli convolutions and Hausdorff dimension

For independent fair signs $\varepsilon_j$, write $\nu_{\beta^{-1}}$ for the law of $W=\sum_{j\ge0}\varepsilon_j\beta^{-j}$ and $H_N$ for the Shannon entropy in nats of the partial sum of $N$ terms, merging equal atoms (§1, pp. 2–3).
Theorem 1.1 (p. 3) states that every quartic Salem number $\beta$ gives $\dim_H\nu_{\beta^{-1}}<1$, where the measure dimension is the infimum of the dimensions of full-measure Borel sets.
For $\beta>2$ the one-digit bound suffices (p. 25).
In $(1,2)$, Proposition 3.1 (p. 10) gives just the larger real roots of $P_1=X^4-X^3-X^2-X+1$ and $P_2=X^4-2X^3+X^2-2X+1$.
The authors separate the qualitative proof from the computations in Appendices A–C (pp. 25–35).
Theorem 1.2 (p. 3) reports dimension deficits exceeding $1.4\cdot10^{-23}$ and $7.8\cdot10^{-22}$ respectively.

<a id="returns"></a>
### Reciprocal differences and controlled returns

For either $P$, put $r=\beta^{-1}$ and denote the neutral pair by $\zeta,\bar\zeta$.
Equations (3.2)–(3.4) and Definition 3.3 ([p. 12](../../../literature/pdf/CFMZ26b--arxiv-v2.pdf#page=12)) use an integral Laurent polynomial $K$ with $K(\beta)\ne0$ and $K(X^{-1})=\pm X^{-2s_K}K(X)$ for integral $s_K$.
The orbit coordinate $Y_i$ is the representative in $[-1/2,1/2)$ of $-\beta^{i-1}K(\beta)/P'(\beta)$ modulo one.
Removing the oscillation of amplitude $\Delta=2|K(\zeta)/P'(\zeta)|$ on the right of the core leaves a sequence $H$ with geometric tails and action $E=\sum_{i\in\mathbb Z}V(H_i)$, where $V(t)=-\log\cos^2(\pi t)$.
Lemmas 3.2 and 3.4 (pp. 11, 13–14) give the respective seeds $(1+X+X^{-1})^3$ and $(X+X^{-1})^4$.

Under (4.1), Lemma 4.1 (pp. 14–16) replaces $K$ by $(1-X^{-L})K$ for even $L$ exceeding the core length $\ell$.
This multiplies the real coefficient by $1-r^L$ and the amplitude by $|1-\zeta^L|$.
The bound (4.4) includes $2E$, perturbations of both cores and a gap cost proportional to $(L-\ell)\Delta^2$.
Lemma 5.1 and Proposition 5.2 ([pp. 17–21](../../../literature/pdf/CFMZ26b--arxiv-v2.pdf#page=17)) exploit $\min_{1\le q\le T}|1-\zeta^{2q}|\le2\pi/T$ for positive integers $T$.
With $\Delta=\Delta_{k-1}$ they choose $2\ell<L_k\le\Delta^{-3/2}$ and obtain $\Delta_k<32\cdot16^k\Delta^{5/2}$.
For the prepared sequence, (5.2) gives $E_k\le C_E2^k$ and $\log(1/\Delta_k)\ge26(5/2)^k$.

### From Fourier coefficients to finite entropy

Equations (5.7)–(5.9) and (6.2)–(6.3) (pp. 22–23) connect $Y_j^{(k)}\equiv c_k\beta^j\bmod 1$ to the cosine product for $|\widehat\nu_{\beta^{-1}}(\pi|c_k|\beta^n)|^2$.
For $|H_j^{(k)}|\le h r^{j-\ell_k+1}$ on $j\ge\ell_k$ and $0<h<1/100$, $0\le\Delta_k<1/100$, Lemma 6.2 bounds the action up to any index $n\in[0,J]$ by $E_k+O_{\beta,h}(\Delta_k+(J+1)\Delta_k^2)$ after restoring the oscillation.
It requires no comparison between $J$ and the core length $\ell_k$.
Lemma 2.1 ([pp. 5–8](../../../literature/pdf/CFMZ26b--arxiv-v2.pdf#page=5)) takes $M$ frequencies in $[\pi,\beta^N]$ with successive ratios at least $Q>2$ and Fourier moduli at least $a$, where $0<a\le1/2$.
A positive trigonometric product, relative entropy and the $O_\beta(N^2)$ count of distinct atoms per enlarged cell from the norm estimate (2.6) give
\[
H_N\le N\log\beta-\tfrac12 Ma^2+2\log N+C_{\beta,Q}(a).
\]

For fixed quartic Salem $\beta$ with $\beta^2>2$, Proposition 6.3 ([pp. 24–25](../../../literature/pdf/CFMZ26b--arxiv-v2.pdf#page=24)) uses the congruence, geometric right tail, $0<c_*\le |c_k|\le h<1/100$, $\Delta_k\to0$ and $E_k=o(\log(1/\Delta_k))$.
Taking $N=J=\lceil1/\Delta_k\rceil$ and every second eligible exponent ($Q=\beta^2$) gives $H_N<N\log\beta$ at one finite scale.
The independent block cover in Lemma 2.3 (pp. 9–10) gives $\dim_H\nu_{\beta^{-1}}\le H_N/(N\log\beta)$ for every $\beta>1$.

The return estimate controls a single neutral pair.
With several pairs the same delay must act on every component.
The paper supplies neither a simultaneous estimate controlling the gap cost nor a degree-independent positive gap for logarithmic Mahler measure.
