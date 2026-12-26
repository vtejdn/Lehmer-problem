# Voutier on Boyd's conjecture and the non-reciprocal Mahler spectrum

<a id="overview"></a>
## Unaudited discovery overview

This overview covers Paul M. Voutier's public preprint [arXiv:2612.35409v1](https://arxiv.org/abs/2612.35409v1) (math.NT, 21 December 2026).
I checked the text and rendered pages of the [retained Vou26 PDF](../../../literature/pdf/Vou26--arxiv-v1.pdf) for definitions, statements and proof strategy.
Printed pages 1–19 coincide with the PDF positions.
The PDF has bookmarks but no printed table of contents.
The proofs, cited inputs and computations remain unaudited here.
Section 1.3 (p. 4) reports seven explicit premises in the Lean formalization.
I did not inspect the formalization or the PARI/GP code.

### The sharp trinomial bound

Section 1.1 (pp. 1–2) uses total multiplicative Mahler measure \(M(P)=|p_d|\prod_i\max(1,|\alpha_i|)\) for \(P(z)=p_d\prod_i(z-\alpha_i)\).
For the primitive minimal polynomial of \(\alpha\), the total logarithmic measure is \(\log M(P)=d h(\alpha)\), where \(h\) is the absolute logarithmic Weil height.
Write \(P^*(z)=z^dP(1/z)\).
Non-reciprocal polynomials here have positive degree, \(P(0)\ne0\) and \(P^*\ne\pm P\).

Theorem 1.4 (p. 2) strengthens Flammang's conjecture (Conjecture 1.3).
For every monic irreducible non-reciprocal \(P\in\mathbb Z[z]\) with \(M(P)<\mu\), it gives
\[
 P C_P=z^n+\epsilon z^k+\delta,\qquad
 C_P\in\{1,\Phi_3(z^g),\Phi_6(z^g)\},\qquad
 g=\gcd(n,k),\quad 0<k<n,\quad \epsilon,\delta\in\{\pm1\}.
\]
The strict cutoff is \(\mu=M(P_0)=1.3956780534879\ldots\), where \(P_0=z^7+z^6+z^5+z^4-z^2-z-1\).
The paper states that \(P_0\) is irreducible and non-reciprocal and divides no trinomial of height one (pp. 17–18).

### Recovering the polynomial from its reciprocal quotient

Irreducibility and non-reciprocity give \(\gcd(P,P^*)=1\) and exclude roots on the unit circle.
Reflecting the interior roots gives \(f_P=(p_d/P(0))P/P^*=F/G\), where \(F,G\) are holomorphic near the closed unit disk, bounded there by \(M(P)\) and equal to one at zero (equation (1.1), p. 2, and Lemma 2.1, pp. 4–5).
Since \(M(P)<2\), the leading and constant coefficients are units, so \(f_P\) has integral Taylor coefficients.
Proposition 1.5 (p. 3) chooses \(Q=P\) or \(P^*\) so the first two nonconstant terms \(a_jz^j,a_kz^k\) of \(f_Q\) have coefficients \(\pm1\), with \(j<k\) and \(k\ne2j\).
They determine \(T_Q=z^{j+k}-a_kz^j-a_ja_k\) and \(f_Q=f_{T_Q}\).

Lemma 3.1 (p. 8) bounds the first nonzero coefficient of \(pf_P-q\) by applying Cauchy's formula to \(pF-qG\).
To exclude a first discrepancy with the trinomial, §§3–4 use positive definite matrices to choose the polynomial multipliers and Parseval estimates for exceptional coefficient patterns (Tables 3.1 and 4.1, pp. 9–16).
One pattern forces \(f_{P_0}(\pm z^g)\) and hence measure exactly \(\mu\) (Lemmas 3.4–3.5, pp. 13–15).
Reducing the equal fractions recovers the monic associate of \(Q\) from \(T_Q\) after removing \(\gcd(T_Q,T_Q^*)\), identified in (5.1)–(5.3) on p. 17.

### Limit points and reciprocal factors

Corollary 1.6 (p. 3, argument on pp. 18–19) identifies the irreducible non-reciprocal spectrum \(L_0^{(I)}\) in \((1,\mu)\) with the measures in that interval of signed trinomials as above with \(n>2k>0\) and \(\gcd(n,k)=1\).
The table on p. 3 specifies the signs and congruences below \(\rho=M(1+x+y)=1.381356444518\ldots\).
The proof cites Theorem 1.5 of reference [11] for these congruences and uses Boyd–Lawton specialization to identify \(\rho\) as the smallest limit point and the only one below \(\mu\).

Boyd's Conjecture 1.2 concerns all non-reciprocal polynomials.
Corollary 1.7 (pp. 3, 19) assumes a uniform Lehmer bound \(M>1\Rightarrow M\ge c\) with \(c\ge\rho/\theta_0=1.042755129092\ldots\), where \(\theta_0=M(z^3-z-1)\) is the plastic number.
For a non-reciprocal product \(P R\) of measure below \(\rho\) with \(P\) an irreducible non-reciprocal factor, Smyth's bound \(M(P)\ge\theta_0\) and that hypothesis force \(M(R)=1\), giving Boyd's conclusion conditionally.
For reciprocal \(R\) one has \(f_{PR}=f_P\) regardless of \(M(R)\), so the coefficient comparison cannot detect the measure of that factor.
