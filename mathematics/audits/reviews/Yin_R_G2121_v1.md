---
author: Yin
---

# Independent review of the simultaneous comparison and rational projection in C933 v106

## Finding

At 2026-12-26T04:50 UTC I found the full [statement of C933 v106](../../claims/Yin_C_G0933_v106.md#statement) supported by the argument at the specified inputs.
I found no mathematical gap in (1)–(14), including the simultaneous quantifier in (2), the cost of clearing in (4) and (5), and the two Laurent choices.
The lower bound for the measure of every nonzero integral output uses the nonzero skew cross term.
The general estimate (4) controls squared norms and leaves the general height question open.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer in a fresh isolated context with no role in proof development or repair.
I received the fixed path and digest, the review scope and questions, the original objective and the main agent's startup and allocation information.
I verified SHA-256 `AA5106585E7DC04D40ACF09F3269672B5ECD30920B53FDBF3C22D593D4F588F3` over all 24,126 working-file bytes of `Yin_C_G0933_v106.md`, lines 1–432, before any assessment append.
I formed my initial findings from the candidate and the relevant mathematical passages of its inputs before consulting prior project decisions or review findings.
I then checked the applicable selections, source evidence and the cited findings at the interfaces bound below.
I had no proposer dialogue or author defense.
This is an intermediate proof review and makes no Task decision.

### Conditioning on the returns

The growth hypothesis gives both \(\log n=o(n\mu)\) and \(\delta_n=o(\mu)\), since \(d\ge1\) and \(\log(n+1)\le\log(4n)\).
In particular \(n\to\infty\) and \(n\mu\to\infty\).
Irreducibility and positive measure rule out roots of unity.
Equal evaluations of the two words at a root give \(W_i=P R_i\) by minimality and monic division.
Equality of their weights then gives \(P(1)R_i(1)=0\), hence \(X-1\mid R_i\).
The converse follows by evaluation.
This equivalence needs no integral Bézout identity for \(P,X-1\).

For all sufficiently late terms the hypotheses of v101 hold, including \(\mu\le10^{-3}\).
Cauchy–Schwarz on the support in v101 gives \(p\ge((n+1)(4n)^d e^{(n-1)\mu})^{-1}\ge e^{-n(\mu+\delta_n)}\).
Independence gives the factor \(p^{-M}\) in (6) and only \(p^{-1}\) for a one-row event.
For that row, v66 with modulus \(P^2\) and mask \(I_n\) allows repeated roots and gives the collision exponent \(2\mu-L_2(2\mu)\) before conditioning.
This is a finite estimate with \(2\mu<(\log 2)/2\) eventually.
The repetitions in v66 remove the polynomial-dependent error for each fixed modulus before its bound is used along the sequence.
Intersecting with the conditioning event can only decrease the unconditioned numerator.
The loss \(L_2(2\mu)\le4e^{-1/(108\mu)}=o(\mu)\) leaves at least \(\mu/2\) in (7).
The conditional probability of even one row divisible by \(P^2\), including a zero row, is at most \(n^2 e^{-n\mu/2}\to0\).

### The sample event and the multiplier

Under \(\mathbb P_0\) the \(nM\) disagreements are independent fair bits.
Hoeffding with width one and deviation \(\sqrt\mu\,nM\) gives (8), as does the centered exponential moment at \(s=\pm4\sqrt\mu\).
Given the past columns, the rank \(r\) and an orthonormal frame \(J\) are fixed and \(w_j\) retains its product law.
The two fair bits per entry give \(\cosh^2(t_i/2)\le e^{t_i^2/4}\).
For standard real Gaussian \(g\) in dimension \(r\), integrating \(e^{g^{\mathsf T}J^{\mathsf T}w_j}\) in \(g\) first gives \(e^{\|J^{\mathsf T} w_j\|^2/2}\).
In the other order the bound is \(\mathbb E_g e^{\|Jg\|^2/4}=2^{r/2}\) by the isometry of \(J\) and Gaussian rescaling.
The nonnegative measurable integrand permits Tonelli, and rank zero gives one.
The previous factors are measurable with respect to the past at each step, so backward conditioning bounds the moment by \(\prod_{j<n}2^{j/2}=2^{n(n-1)/4}\).
On \(T-N>4\mu nM\) the exponential \(e^{(T-N)/2}\) exceeds \(e^{2\mu nM}\), giving (9) by integration.
After (6) the two tail bounds still vanish since \(n^2=o(\mu nM)\).
No independence of columns under the conditioned law is used.

On the resulting event, \(N\ge nM/4\), \(N\ge T/2\) and \(N/T\to1\).
Each \(e_j\) annihilates the columns before \(j\), so the negative powers in its summand of \(A\) vanish and its constant contribution before normalization is \(\|e_j\|^2\).
Consequently \(A(0)=1\), and \(P(0)=1\) removes the possible monomial denominator from divisibility by \(P\).
The \(e_j\) are pairwise orthogonal even if some vanish.
Thus \(\sum_j z^je_j\) has squared norm \(N\) on the circle, and the Hermitian product with \(W(z)\) gives \(NA(z)\).
This proves \(S\ge N|A|^2\).
Finite Fourier orthogonality gives \(0<\epsilon=\|A\|_2^2-1\le(T-N)/N\le16\mu\), with strict positivity because \(P\) is nonconstant and divides \(A\).
Centered Jensen at radius one gives \(m(A)\ge0\), including boundary zeros.
Integrating the logarithmic inequality proves (1).

### Simultaneity in the integral polynomial

Shifting \(Q\) by a Laurent unit preserves all the norms in (2) and membership in \((P)\).
For the shifted polynomial, \(P(0)=1\) gives an integral formal quotient with infinitely many nonzero coefficients, since a finite quotient would contradict \(P\nmid Q\).
Thus the first crossing \(b\) exists.
Since the error uses only coefficients strictly before \(k\), Cauchy–Schwarz and minimality of \(b\) give
\[
  \big|[X^k]\,(Af)-f_k\big|^2
  \le \epsilon\sum_{\ell=0}^{k-1}|f_\ell|^2\le\tfrac14
  \qquad(0\le k\le b).
\]
This includes the empty sum at \(k=0\) and allows an arbitrarily large \(f_b\).
Each nonzero integer coefficient therefore contributes at least \(|f_k|^2/4\) to the corresponding squared coefficient of \(Af\).
This gives \(\|Af\|_2^2\ge1/(16\epsilon)\).

The circle comparison uses the polynomial \(Af=(A/P)Q\).
Off the finite zero set of \(P\), \(S|Q/P|^2=D|Q|^2\ge N|Af|^2\).
The polynomial expressions supply integrability across the exceptional set.
Integration gives \(N/(16\epsilon)\ge T/(512\mu)\) as a lower bound for the sum in (2).
The event and \(A\) depend only on the words, while the first crossing may depend on \(Q\).
There is no union bound over polynomials or convergence assumption on \(f\).

### Projection, zeros and clearing

Where \(D>0\), \(F\) is the Hermitian product of \(R\) with \(V\).
The residual \(V-qR\) lies in the orthogonal complement of the complex line spanned by \(R\), whereas \((q-u)R\) lies in the line.
Pythagoras proves the minimizing identity and \(D|q|^2\le J_V\).
At a zero of \(D\) all \(R_i\) vanish and the objective is constant in \(u\).
There are only finitely many such points, since \(T>0\) implies \(D\ne0\) as a Laurent polynomial.
The unique values elsewhere determine the rational function, even if it has poles at exceptional points.
When \(F=0\) identically, \(q=0\), \(h_\partial(P,q)=\mu\), and no multiple can satisfy \(P\nmid Q\).
This includes \(L=0\).

Away from zeros of \(S\), divide by \(S=|P|^2D\) to obtain the maximum bound (11).
The nonzero Laurent polynomials used inside logarithms have only integrable logarithmic singularities.
Jensen for \(-\log\) applies to \(S+J_V\) of mean \(T+L\), and (1) controls the subtracted integral of \(\log S\).
This gives (3).
Multiplying the projection bound by \(|\Lambda|^2\) and integrating gives (4) by (2), even for a nonconstant multiplier.
For scalars the left side equals \(|\Lambda|^2 L\), giving the stated threshold and excluding \(\Lambda=1\) eventually for bounded \(L/T\) and \(P\nmid Q\).

For \(F\ne0\), inverting \(X\) preserves the other primes, including integer primes.
One can shift to ordinary polynomials for Gauss's lemma since monomial shifts preserve content.
The primitive representative \(G\) divides \(F,D\) integrally and the content of \(F/G\) equals \(c\).
Thus (12) leaves \(F_0\) primitive and coprime to \(D_0\) over the rational Laurent ring, even if \(D_0\) has nontrivial content.
From \(D_0Q=c\Lambda F_0\), coprimality gives rational divisibility by \(F_0\) and primitivity upgrades it to integral divisibility.
Conversely \(Q=YF_0\) is obtained with \(\Lambda=YD_0/c\).
This uses precisely rational-coefficient Laurent polynomial multipliers.
Allowing arbitrary rational functions as multipliers would permit \(1/q\) and destroy the restriction on the numerator.

Including zero, the integral outputs form the principal ideal generated by \(F_0\), whose generators differ by signed monomials.
For nonzero outputs, additivity and \(m(Y)\ge0\) prove (13).
A unit attains equality and a common shift makes both \(\Lambda,Q\) ordinary polynomials if required.
A cyclotomic factor of \(Y\) costs zero as well.

### The common factor and the integer content in the skew case

For \(B^\sharp=-B\ne0\), \(U>0\) and \(P^\sharp F=S+B\) cannot vanish identically, since its real part on the circle is \(S\).
The skew condition means \(B\) is purely imaginary on the circle and allows isolated zeros.
Almost everywhere,
\[
  |q/P|^2=1+|B|^2/S^2\le 1+J_\Delta/S
\]
by Cauchy–Schwarz.
In particular the maximum is \(|q|\) there, and the same logarithmic argument with \(T+U\) gives both bounds in the first line of (5).

Taking the involution of \(B=P^\sharp E\) gives \(PE^\sharp=-X^{-d}PE\).
After cancellation, \(X^dE^\sharp=-E\), while \(X^d(PD)^\sharp=PD\).
This verifies the sign and factor two in (14).
The integer \(c\) divides \(F\) and \(X^dF^\sharp\), and \(G\) divides \(E=F-PD\) integrally.
No integer prime divides \(G\), so unique factorization gives \(cG\mid 2E\) with full multiplicities, including at the prime two.
This uses no comaximality claim.
Since \(E\ne0\), the integral quotient has nonnegative measure.
The two estimates are
\[
  m(F)\ge\log N-\mu,\qquad
  m(cG)\le m(2E)=\log 2+m(B)-\mu
       \le\log 2+\tfrac12\log(TU)-\mu .
\]
The first uses \(|S+B|\ge S\).
The last uses Jensen on \(|B|\) and \(\int |B|\,d\nu\le\int\sqrt{S J_\Delta}\,d\nu\le\sqrt{TU}\).
The two occurrences of \(-\mu\) cancel in (13), giving the second line of (5) with \(N\ge T/2\), even when \(P\mid Q\).
For \(U=o(T)\) the upper bound tends to zero and the lower bound diverges.
If \(B=0\), then \(E=0\) and \(q=P\), which explains the exclusion.

### The enlarged list and the original question

Reversal takes \(P\) to an associate and the appended cofactor is \(X^{-d}R_i^\sharp\).
Its modulus equals \(|R_i|\) on the circle, so the cost doubles for the same \(Q\).
With \(N'=2N\) the logarithmic inequality increases by \(\log 2\) on both sides.
All estimates thus extend to the doubled list without treating the new rows as independent.

For either choice, the two monomials on paired rows contribute \(U=2\) and give \(B^\sharp=-B\) and \(E=X^aR_r^\sharp-X^{d-a}R_r\).
At any root \(\alpha\) of \(P\), both \(R_r(\alpha)\) and \(R_r(\alpha^{-1})\) are nonzero by exact multiplicity, reciprocity and irreducibility.
Vanishing for both \(a=0,1\) would give \(\alpha^{2a}R_r(\alpha^{-1})=\alpha^d R_r(\alpha)\) twice and force \(\alpha^2=1\).
Thus at least one choice makes \(B\ne0\) and \(F(\alpha)=E(\alpha)\ne0\), so \(P\) cannot divide the primitive reduced numerator.
Here \(2/T'\to0\) on the event.

The opening reduction uses v35 only to supply strict records under failure of the unrestricted gap.
These records are monic, irreducible, nontorsion and have nonzero constant coefficient.
If \(P\nmid Q\) and the joint heights were bounded along an infinite subsequence, the criterion in C147 v199 would bound \(m(P)\) away from zero there, contradicting \(m(P)\to0\).
A Laurent shift preserves that test.
The theorem supplies neither such a subsequence nor the existence of measures tending to zero.

I checked the local inputs and their recorded reviews only at the indicated uses.
I accepted the external statements at the scopes documented in the cited units and findings, checking their hypotheses here.
For the two direct PDF citations I used the retained passage evidence in R1946 and R1932.
I did not reopen the original texts, independently audit their proofs or repeat the full proofs of the earlier Claims.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C933 v106 opening](../../claims/Yin_C_G0933_v106.md#the-cost-of-one-integral-comparison-for-many-balanced-returns) | Conditional motivation, proposed test and scope of the introductory claims. |
| [Finding](#finding) | [C933 v106 statement](../../claims/Yin_C_G0933_v106.md#statement) | Full hypotheses, definitions, sample law, quantifiers, (1)–(5), limiting claims and reversal assertion. |
| [Finding](#finding) | [Conditioning](../../claims/Yin_C_G0933_v106.md#conditioning) | Growth assumptions, support size, bounds (6) and (7), double factors, zero rows and union bound. |
| [Finding](#finding) | [Preceding columns](../../claims/Yin_C_G0933_v106.md#columns) | Orthogonal projections, (8)–(9), conditional moments, ranks, iteration and the common event. |
| [Finding](#finding) | [Polynomial multiplier](../../claims/Yin_C_G0933_v106.md#multiplier) | Polynomial divisibility, constant term, orthogonal vectors, (10) and the logarithmic part of (1). |
| [Finding](#finding) | [First crossing](../../claims/Yin_C_G0933_v106.md#penalty) | Laurent shift, formal integral quotient, prefix error, polynomial comparison and simultaneous (2). |
| [Finding](#finding) | [Pointwise minimization](../../claims/Yin_C_G0933_v106.md#projection) | Orthogonal residual, uniqueness, exceptional sets, (11), logarithmic bound (3), cost (4) and scalar case. |
| [Finding](#finding) | [Clearing denominators](../../claims/Yin_C_G0933_v106.md#clearing) | Primitive gcd, content, (12), exact integral outputs, (13), ordinary shifts and equality cases. |
| [Finding](#finding) | [Skew cross term](../../claims/Yin_C_G0933_v106.md#skew) | Both lines of (5), nonvanishing, (14), joint divisibility, logarithmic bounds and limits. |
| [Finding](#finding) | [Reversals](../../claims/Yin_C_G0933_v106.md#choices) | Doubling, exact multiplicity, the two monomial choices and coprimality after reduction. |
| [Finding](#finding) | [Scope and input evidence](../../claims/Yin_C_G0933_v106.md#scope) | Limits of (2), (4) and (5), role of the motivating results and all cited evidence. |
| [Finding](#finding) | [G0001 objective](../../tasks/Yin_T_G0001_v1.md#contract) | Unrestricted nonzero integer polynomials and total natural logarithm, solely to check the opening motivation. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | Strict decreases, irreducibility and reciprocity for the motivating sequence. |
| [Finding](#finding) | [C933 v35 decision](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | Selection of the record reduction and R1890. |
| [Finding](#finding) | [C147 v199 height](../../claims/Yin_C_G0147_v199.md#height) | Joint logarithmic integral for nonzero integral pairs with circle probability. |
| [Finding](#finding) | [C147 v199 criterion](../../claims/Yin_C_G0147_v199.md#criterion) | Uniform positive gap for the stated irreducible family under the bounded pair hypothesis. |
| [Finding](#finding) | [C147 v199 decision](../../claims/Yin_C_G0147_v199.md#decision-bounded-pair-height) | Selection of the height identity, irreducible criterion and R1473. |
| [Finding](#finding) | [C933 v101 returns](../../claims/Yin_C_G0933_v101.md#statement) | Word range, balancing, small-measure hypotheses and finite collision cost. |
| [Finding](#finding) | [C933 v101 support](../../claims/Yin_C_G0933_v101.md#collision) | Extra weight coordinate, full evaluation support and reciprocal lower bound on collision probability. |
| [Finding](#finding) | [C933 v101 decision](../../claims/Yin_C_G0933_v101.md#decision-balanced-returns-and-zero-law) | Selection of the support count and R2116. |
| [Finding](#finding) | [C933 v66 finite bound](../../claims/Yin_C_G0933_v66.md#statement) | Monic modulus with multiplicities, finite collision entropy and (1)–(2) at twice the measure. |
| [Finding](#finding) | [C933 v66 circle norm](../../claims/Yin_C_G0933_v66.md#gram) | Finite coefficient identity and extension by monomial shifts. |
| [Finding](#finding) | [C933 v66 collisions](../../claims/Yin_C_G0933_v66.md#masks) | Independent difference, two-copy probability and removal of the fixed-modulus error. |
| [Finding](#finding) | [C933 v66 decision](../../claims/Yin_C_G0933_v66.md#decision-exponential-error-for-every-finite-mask) | Selection of the finite estimate, Gram and mask passages and R2008. |
| [Finding](#finding) | [C933 v71 Gaussian](../../claims/Yin_C_G0933_v71.md#shift) | Scalar normalization at zero frequency with variance one. |
| [Finding](#finding) | [C933 v71 decision](../../claims/Yin_C_G0933_v71.md#decision-weighted-carry-transitions) | Selection of the shift calculation and R2016. |
| [Finding](#finding) | [C934 v1 localization](../../claims/Yin_C_G0934_v1.md#identity) | Surviving primes and units after inverting the variable. |
| [Finding](#finding) | [C934 v1 decision](../../claims/Yin_C_G0934_v1.md#decision-laurent-matrix-gap) | Selection of the factorization passage, localization argument and R1932. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | arXiv:0905.0604v1, §1, pp. 1–2, total logarithm, root formula, boundary zeros and Laurent shifts. |
| [Finding](#finding) | [Hoe63](../literature/Hoe63/Yin_U001.md#independent-sum) | Theorem 2, (2.6), printed p. 16, both tails for independent width-one variables before conditioning. |
| [Finding](#finding) | [Tao11 Tonelli](../literature/Tao11/Yin_U001.md#fubini) | Preliminary edition, Theorem 1.7.15, pp. 200–201, both orders for the nonnegative integrand on the product of a finite space and a Gaussian space. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | TIFR electronic text, Part I, §1.2, (1.2), centered logarithmic modulus and boundary zeros. |
| [Finding](#finding) | [BV04](../literature/BV04/Yin_U002.md#jensen-probability) | Seventh printing, §3.1.8, (3.5), pp. 77–78, convex negative logarithm on almost surely positive arguments. |
| [Finding](#finding) | [Tao11 Markov](../../literature/pdf/Tao11--author-preliminary.pdf#page=251) | Preliminary edition, p. 235, Exercise 1.4.36(vi), threshold bound for a nonnegative exponential via R1946. |
| [Finding](#finding) | [Hun74 Gauss's lemma](../../literature/pdf/Hun74.pdf#page=188) | III.6, Lemmas 6.11–13 and Theorem 6.14, pp. 162–164, content and factorization before localization via R1932. |
| [Finding](#finding) | [Hun74 polynomial domain](../../literature/pdf/Hun74.pdf#page=190) | Theorem 6.14 for the polynomial unique factorization domain, through R1932. |
| [Finding](#finding) | [R2116](Yin_R_G2116_v1.md#finding) | Reviewed v101 balanced kernel and full support estimate with the extra coordinate. |
| [Finding](#finding) | [R2008](Yin_R_G2008_v1.md#finding) | Reviewed v66 repeated roots, finite norm identity, small loss and removal of both mask errors. |
| [Finding](#finding) | [R2016](Yin_R_G2016_v1.md#finding) | Scalar Gaussian transform and its zero-frequency value in v71. |
| [Finding](#finding) | [R1946](Yin_R_G1946_v1.md#finding) | Use of the nonnegative Markov bound and its precise preliminary-edition locator only. |
| [Finding](#finding) | [R1932](Yin_R_G1932_v1.md#finding) | Polynomial factorization passages and preservation of integer primes under localization. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Coverage of strict decreases and eventual reciprocity in v35, for motivation. |
| [Finding](#finding) | [R1473](Yin_R_G1473_v1.md#finding) | Coverage of the height definition and uniform positive gap in the irreducible criterion. |
