---
author: Yin
---

# Witt jet equalizers with a bounded number of probe rows

<a id="statement"></a>
## A constant matrix outside a hypersurface

The [Witt jet question in S15](../strategies/Yin_S_G0015.md#next-step) asks for one polynomial matrix which annihilates different probe differences at many labels and recovers the probe input at a specified target.
We give a necessary condition in characteristic zero.
For fixed tuple dimension and Witt length the degree bound for the exceptional hypersurface is uniform in the jet multiplier when the number of probe rows and the degree-to-order ratio are bounded.

Fix positive integers \(f,s,r\), real \(C,\rho>0\) and a positive integer \(T\) with \(\rho T\ge 2r\).
Take a finite list of labels \(z_i\in\mathbb Z^f\), possibly repeated, with rational matrices \(D_i\) of \(r\) rows and arbitrary finite column counts.
Take a target \(z_*\in\mathbb Z^f\) and \(S\in\mathbb Q^{r\times a}\), \(1\le a\le r\).
All these data are fixed before the prime \(p\) varies.
Write \(P=p^{s-1}\), and use the [Witt slots and formal jets](#witt) below.

Suppose that for arbitrarily large primes \(p\) there is an \(a\times r\) matrix \(G\) of scalar polynomials over \(\mathbb F_p\) on \(f\) length-\(s\) Witt vectors, of weighted degree at most \(CTP\) entrywise, with
\[
        GD_i\equiv0\ \text{at }z_i\quad\text{for every }i,\qquad
        GS\equiv I_a\ \text{at }z_* .                                  \tag{1}
\]
The congruences are through weight \(\rho TP\), reducing matrix entries at primes away from their denominators and applying the integer map to labels.
Only the value of the second congruence will be needed.

Define \(\mathcal B(f,s,R)\) for \(R\ge1\) by starting at \(R\) and doing the following \(s-1\) times.
Apply \(x\mapsto32x^2\) successively \(f\) times and then double the result.
For the final value \(x\), put \(\mathcal B(f,s,R)=\lceil fx+1\rceil\).
Set
\[
               B=\mathcal B(f,s,\max(1,2rC/\rho)).
\]
There are a constant matrix \(M\in\mathbb Q^{a\times r}\) and a nonzero polynomial \(b\in\mathbb Q[Z_1,\ldots,Z_f]\) of ordinary total degree at most \(B\) such that
\[
 \boxed{\quad MS=I_a,\qquad MD_i=0
           \quad\text{if }b(z_i)\ne0\ \text{or }z_i=z_* .\quad}        \tag{2}
\]
In particular, for alternatives \(S_{i,\ell}\) take \(S=S_{*,1}\) and let \(D_i\) be the horizontal concatenation of the differences \(S_{i,1}-S_{i,\ell}\) for \(\ell\ge2\), including the target differences in the list.
The conclusion includes \(MD_*=0\) even if \(b(z_*)=0\).
For a target with only a left inverse condition there is no assertion about differences omitted from the list.
There is no energy hypothesis, so any additional upper bound on positive-slot energy is allowed.

For two probes \(u_i e_1,v_i e_2\) on separate rows with \(u_i v_i\ne0\), (2) puts every label with \(u_i/v_i\ne u_*/v_*\) on one such hypersurface.
Indeed \(M\) has entries \(1/u_*,1/v_*\) on these rows.
At a repeated target label even one unequal ratio contradicts (1) at weight zero for all sufficiently large primes.

<a id="origin"></a>
## Source and scope of the argument

This proof draft is a project deduction by Yin's research delegate on 2026-12-13 UTC for the [unrestricted Lehmer question](../tasks/Yin_T_G0002_v1.md#contract).
The model for (1) is OpenAI, [Ope26l](../audits/literature/Ope26l/readme.md), *The abc conjecture*, 11 December 2026, §§2.1–2.3, Theorem 2.1, (2.2), pp. 9–12.
The argument uses the Witt operations of Lemma 2.2 and adapts the last-slot determinant and Frobenius extraction of §3.3, Lemma 3.4, pp. 15–16.
Compare OpenAI, [Ope26m](../audits/literature/Ope26m/readme.md), *Vojta's conjecture and strong Bombieri–Lang*, 11 December 2026, §6.4, Lemma 6.3, (6.7), pp. 41–43, for elimination in a derivative ideal.
The single-target formulation with auxiliary labels in that paper is Theorem 3.1, (3.2)–(3.3), pp. 16–17.
The [Ope26l source unit](../audits/literature/Ope26l/Yin_U001.md#ope26l-u001) and [Ope26m source unit](../audits/literature/Ope26m/Yin_U001.md#ope26m-u001) give the wider context.

The delegate read the indicated passages directly.
We give the needed algebra below, including the argument that keeps the ratio of degree to index bounded by using all columns of the determinant.
The projection gives a power in the ideal, with no bound requested on the multiplier degrees.
Neither external obstruction theorem, the existence of tensor functionals, nor any companion claim about tensor ranks or probe heights is a premise.

<a id="witt"></a>
## Witt addition, translation and invariant derivatives

**Definition.**
For a prime \(p\), write \(W_s\) for the \(s\) coordinates \(X_0,\ldots,X_{s-1}\) with the \(p\)-typical Witt ring operations.
Over a polynomial ring over \(\mathbb Z\) they are determined by requiring each ghost polynomial
\[
              w_j(X)=\sum_{i=0}^j p^i X_i^{p^{j-i}}
                    \qquad(0\le j<s)
\]
to preserve addition, negation and multiplication.
We use the reductions of these laws in characteristic \(p\).
On \(f\) vectors the slots are \(X_{ij}\), \(1\le i\le f\), \(0\le j<s\), and \(X_0\) for a tuple denotes all its base slots.
Slot \(j\) has weight \(p^j\).
The weighted degree of an ordinary polynomial in the slots is the maximum of its monomial weights, counted with multiplicity.
We always use formal polynomials, including over a finite field.

For completeness, write \(C_j\) for the result of an operation on the input ghosts, and \(\phi\) for substitution of the \(p\)-th powers of the input slots.
Then \(C_j\equiv\phi(C_{j-1})\pmod{p^j}\) for \(j\ge1\).
If the earlier output slots \(A_i\) are integral, then \(\phi(A_i)\equiv A_i^p\bmod p\).
Each raising to the \(p\)-th power of two congruent elements modulo \(p^u\), \(u\ge1\), gains at least one power of \(p\) by the binomial theorem.
Thus
\[
 \phi(C_{j-1})\equiv \sum_{i<j}p^i A_i^{p^{j-i}}\pmod {p^j},
\]
so the remaining numerator for \(p^j A_j\) is divisible by \(p^j\).
The base law starts the induction.
Ring identities follow first over \(\mathbb Q\) by triangularity of ghosts and then as integral polynomial identities.
The recursion makes addition homogeneous of weight \(p^j\) in slot \(j\), with linear terms \(X_j+Y_j\) and remaining terms in strictly earlier slots.
Negation has the same homogeneity, and multiplication is bihomogeneous of weight \(p^j\) in each factor separately.

Two integral polynomial vectors whose \(j\)-th ghosts agree modulo \(p^{j+1}\) for all \(j\) agree slotwise modulo \(p\).
Indeed the earlier slots contribute differences divisible by \(p^{j+1}\) by the same powering estimate, leaving the assertion for \(p^j\) times slot \(j\).
Consequently \(pX\) has base zero and slot \(j\) equal to \(X_{j-1}^p\) for \(1\le j<s\) in characteristic \(p\), because the ghost differences before reduction are \(p^{j+1}X_j\).
The unit \((1,0,\ldots,0)\) has additive order \(p^s\), so the integer map identifies \(\mathbb Z/p^s\mathbb Z\) with \(W_s(\mathbb F_p)\) by cardinality.
Its base is ordinary reduction modulo \(p\).

<a id="derivatives"></a>
**Definition.**
For a scalar polynomial \(F\) define
\[
 \partial^{[\alpha]} F(X)=[\Xi^\alpha]F(X+\Xi),\qquad
 \operatorname{ind}_z F
  =\min\{\operatorname{wt}(\alpha):\partial^{[\alpha]}F(z)\ne0\},
\]
with minimum \(+\infty\) for the empty set and Witt addition in the translation.
Equality of jets through weight \(u\) means index strictly greater than \(u\) for the difference.
For real \(u>0\) let \(I_u(F)\) denote the ideal in the slot polynomial ring generated by \(\partial^{[\alpha]}F\) of weight **strictly below** \(u\), including \(F\).
A point has index at least \(u\) exactly when those generators vanish there.

Translation gives the product rule by convolution of multi-indices.
Associativity gives
\[
 \partial^{[\beta]}\partial^{[\alpha]}F
     =\sum_\gamma [\Xi^\alpha\Theta^\beta]\,(\Theta+\Xi)^\gamma
                    \partial^{[\gamma]}F .                            \tag{3}
\]
Every contributing \(\gamma\) has weight \(\operatorname{wt}(\alpha)+\operatorname{wt}(\beta)\) by homogeneity.
A derivative of weight \(v\) lowers the degree bound by \(v\) and lowers the index bound by at most \(v\).
The product and composition laws also hold in the rational function field, using formal expansion at zero increment since a nonzero denominator has nonzero constant term there as a rational function.
For ideals we use two consequences.
If \(A\) is a polynomial combination of derivatives of \(F\) of weight at most \(v\), then \(I_u(A)\subset I_{u+v}(F)\) by (3) and the product rule.
For any integer \(k\ge1\),
\[
                         I_{ku}(F^k)\subset I_u(F),                    \tag{4}
\]
since in each product of \(k\) derivatives of total weight below \(ku\) some derivative has weight below \(u\).

<a id="projection"></a>
## Projecting a large index with a bound in terms of its ratio to the degree

Let \(A,\delta>0\) be fixed, and let \(F\ne0\) over \(\mathbb F_p\) have weighted degree at most \(AP\) on \(W_s^f\).
For all sufficiently large \(p\) in terms of \(A,\delta,f,s\), there is a nonzero ordinary polynomial \(b\) over \(\mathbb F_p\) with
\[
 b(X_0)^{p^s}\in I_{\delta P}(F),\qquad
 \deg b\le\mathcal B(f,s,\max(1,A/\delta)).                           \tag{5}
\]
In particular every point of index at least \(\delta P\) projects into its zero set.
The prime threshold may depend on the two scales separately.

<a id="columns"></a>
### Removing a last slot

Suppose \(s\ge2\).
In a chosen vector let \(x,Y\) be the penultimate and last slots and let \(D\) extract the linear coefficient of a pure increment in \(x\).
When adding such an increment \(u\), earlier slots stay fixed, \(x\) becomes \(x+u\), and the last slot changes by
\[
                   -\sum_{j=1}^{p-1}\frac{\binom pj}{p}x^{p-j}u^j
\]
by subtracting the ghosts with unchanged earlier slots.
Hence \(D=\partial_x-x^{p-1}\partial_Y\) is a derivation of weight \(P/p\) in the sense of (3).
Its \(p\)-fold iterate is a derivation by the product rule in characteristic \(p\).
It kills all coordinates except \(Y\), to which it assigns \(-(p-1)!=1\) in \(\mathbb F_p\), by pairing inverses in the multiplicative group.
Thus \(D^p=\partial_Y\).
A pure last-slot increment is ordinary addition in \(Y\).

Let \(b_0=\deg_Y F\le A\), and take \(p>b_0\).
Over the fraction field in all slots except \(Y\), the polynomials \(D^iF\), \(0\le i\le b_0\), form a basis of the polynomials in \(Y\) of degree at most \(b_0\).
Indeed \(D\) preserves the field and does not increase \(Y\)-degree.
At a first dependence the span of the preceding rows would be stable under \(D\).
It would contain \(\partial_Y^j F=D^{pj}F\) for \(0\le j\le b_0\), which have distinct degrees \(b_0-j\) because \(b_0<p\).
This would require dimension at least \(b_0+1\).

Take the coefficient determinant of these rows, and write it equivalently as
\[
            \Gamma=\det\left([u^j]\,(D^iF)(Y+u)\right)_{0\le i,j\le b_0}.
\]
Indeed expanding the rows around \(Y\) instead of zero multiplies the coefficient matrix by a triangular matrix with diagonal one.
Thus \(\Gamma\ne0\) is independent of \(Y\).
Its weighted degree is at most \(A'P\), where \(A'=(b_0+1)A\).
Each entry in column \(j\) is a linear combination of derivatives of \(F\) of weight \((j+i/p)P\) by (3).
For \(b_0/p\le\delta/2\), set
\[
       \delta'=\frac{\delta}{4}
                     \min\{b_0+1,1+\lfloor\delta/4\rfloor\}.
\]
For every column with \(j\le\delta/4\), any further derivative of weight less than \(\delta P/4\) lies in \(I_{\delta P}(F)\).
In a derivative of a determinant term of weight less than \(\delta'P\), at least one such column receives weight less than \(\delta P/4\).
The product rule proves
\[
                       I_{\delta'P}(\Gamma)\subset I_{\delta P}(F).   \tag{6}
\]
The remaining slots in this vector carry exactly the shorter addition law, so that the ideal on the left can be computed without \(Y\) and extended to the full ring.

If \(R=\max(1,A/\delta)\), then \(\max(1,A'/\delta')\le32R^2\).
Indeed when the minimum is \(b_0+1\) the ratio is \(4A/\delta\).
Otherwise \(b_0\ge1\), \(b_0+1\le2A\) and \(1+\lfloor\delta/4\rfloor\ge\delta/4\).
Apply (6) to one vector at a time until all \(f\) last slots have been removed.
All operations on another vector still use the full length \(s\) in that vector.
The degree and index are still measured in units of \(P\).

<a id="shortening"></a>
### Reducing the degree scale

Write \(F,A,\delta\) anew for the resulting nonzero polynomial in the shorter vectors \(U\) and its two bounds in units of \(P\).
Take \(k=\lceil 2f/\delta\rceil\).
Separate the exponents modulo \(p\) to write
\[
                  H=F^k=\sum_{0\le I_{ij}<p} U^I H_I(U)^p .
\]
This is possible over \(\mathbb F_p\), and each \(H_I\) has weighted degree at most \(kAP/p\).
In \(H(U+\Xi)\) reduce modulo the individual powers \(\Xi_{ij}^p\).
Then \(H_I(U+\Xi)^p=H_I(U)^p\) in the quotient.
Both \(\Xi^I\) and \((U+\Xi)^I\) in the displayed exponent range form bases over \(\mathbb F_p[U]\) there.
In fact the ordinary slot differences \((U+\Xi)_{ij}-U_{ij}\) give a triangular polynomial change of increments with diagonal one and zero constant term.
It and its inverse preserve the ideal of the individual \(p\)-th powers by Frobenius.
The subsequent ordinary shifts by the slots of \(U\) give an invertible triangular change of basis by the binomial theorem.
Comparing coefficients expresses each \(H_I^p\) as a polynomial combination of derivatives of \(H\) through weight
\[
                     f\sum_{j=0}^{s-2}(p-1)p^j=f(P-1).
\]
Choose \(H_I\ne0\).
For an increment index \(\beta\) with \(\operatorname{wt}(\beta)<(k\delta/2)P/p\), we have
\[
 (\partial^{[\beta]}H_I)^p
    =\partial^{[p\beta]}(H_I^p)
    \in I_{k\delta P}(H)\subset I_{\delta P}(F).                      \tag{7}
\]
Indeed the total weight used in (3) is less than \((k\delta/2)P+f(P-1)\le k\delta P\), and (4) applies.
Thus the \(p\)-th power of every element of the new derivative ideal lies in the preceding ideal.
The shorter problem has length \(s-1\), scale \(P/p\), degree factor \(kA\) and index factor \(k\delta/2\).
This at most doubles the ratio bound.

At length one \(P=1\), and we use \(F,A,\delta\) for the polynomial and bounds at that stage.
Now use \(k=\lceil fp/\delta\rceil\) in the same exponent separation with all \(f\) base slots.
Ordinary translation gives \(H_I^p\in I_{k\delta}(F^k)\subset I_\delta(F)\) since \(f(p-1)<k\delta\).
A nonzero \(H_I\) has ordinary degree at most \(kA/p\le fA/\delta+A/p\).
Taking \(p>A\) finishes this step.
Composing the ideal inclusions (6) and (7) with the length-one inclusion gives exactly (5), since each shortening and the final step cost one Frobenius power.
At each removal \(b_0\) ranges over a finite set bounded in terms of the preceding constants.
All choices of \(A,\delta\) before the length-one step therefore range over finitely many possibilities for fixed initial data, allowing one prime threshold.

<a id="span"></a>
## Recovering the coefficient space of a polynomial matrix

Work over \(K=\mathbb F_p(X)\), the rational function field in all slots.
Take \(p>rCT\).
Let \(W\subset\mathbb F_p^r\) be the span of all coefficient rows of \(G\), considering each monomial in each row.
Let \(V_j\subset K^r\) be the span over \(K\) of all rows of \(\partial^{[\alpha]}G\) for \(\operatorname{wt}(\alpha)\le jP\).
We claim
\[
                            V_{r-1}=K W.                             \tag{8}
\]
Every \(V_j\) is contained in \(K W\) by coefficient expansion, and \(V_0\) has dimension at least \(a\) by (1).
In the absence of an equality between successive spaces up to \(V_{r-1}\), this last space has dimension at least \(a+r-1\), hence is all of \(K^r\).
This also settles \(r=1\).

If \(V_j=V_{j+1}\) for some \(0\le j<r-1\), then \(V_j\) is stable under derivatives through weight \(P\).
Indeed differentiate an arbitrary linear combination of the generating rows, using the product rule on the rational coefficients and (3) on the rows.
Take a basis among the generating rows and normalize an invertible square column submatrix to the identity by left multiplication by its inverse.
Every positive derivative through weight \(P\) of each normalized row belongs to \(V_j\) and vanishes on the selected columns.
Restriction to those columns is injective on \(V_j\), so all these derivatives are zero.
Each entry of a normalized row is a quotient of minors of weighted degree at most \(rCTP\).

We show that every such entry \(u\) is constant.
Descend from slot \(s-1\) to slot zero in all vectors, assuming independence of the later slots.
A pure increment \(t\) in one slot \(X_{ij}=y\) then acts on \(u\) by ordinary translation \(y\mapsto y+t\).
Its expansion has zero coefficients in orders \(1,\ldots,p^{s-1-j}\).
Over the field of the other variables a reduced quotient \(A(y)/B(y)\) with vanishing first derivative has \(A'B=AB'\).
For nonzero \(A\), coprimality and the degree drop give \(A'=B'=0\), so both polynomials involve only \(y^p\).
The zero quotient is constant already.
Since \((y+t)^p=y^p+t^p\), repeating this argument at the remaining orders gives a quotient in \(y^{p^{s-j}}\).
The original numerator and denominator have individual degrees at most \(rCTP/p^j<p^{s-j}\), also after reduction.
Thus \(u\) is independent of \(y\), proving the descent.
The normalized rows are therefore constant.
Their constant span contains every coefficient row of \(G\), since the coefficients expressing a row of \(G\) in this basis are exactly its entries on the selected columns.
This proves (8).

<a id="exceptional"></a>
## The exceptional labels and descent to the rationals

Write \(t=\dim W\), so \(a\le t\le r\).
Choose a constant basis of \(W\).
By (8) we can take \(t\) derivative rows of weights at most \((r-1)P\) whose coordinate determinant \(F\) in that basis is nonzero.
Coordinates are obtained by a constant linear map on \(W\), so \(F\) has weighted degree at most \(rCTP\).

Call a label exceptional at this prime when \(W D_i\ne0\).
For such an \(i\), choose a column \(v\) of \(D_i\) giving a nonzero functional \(w\mapsto wv\) on \(W\).
Complete the functional to a basis of the dual of \(W\).
In these new coordinates the same determinant changes only by a nonzero field scalar.
All entries of its first column are derivatives of entries of \(Gv\).
Thus the first column has index strictly greater than \((\rho T-r+1)P\) at \(z_i\) by (1) and (3).
The determinant has at least this vanishing, since all other entries are polynomials.
In particular its index is at least \(\rho TP/2\) by the lower bound on \(\rho T\).
The same \(F\) consequently works at every exceptional label.
Apply (5) with \(A=rCT\) and \(\delta=\rho T/2\).
A nonzero ordinary polynomial of degree at most \(B\) vanishes on all exceptional base tuples \(z_i\bmod p\).

On an infinite subsequence of primes the set \(E\) of exceptional indices is fixed, because the list is fixed and finite.
The integer evaluation matrix on \(\{z_i:i\in E\}\) for all monomials of degree at most \(B\) has a nonzero kernel modulo these primes.
A nonzero minor using every column over \(\mathbb Q\) would survive modulo all but finitely many primes, so a nonzero rational kernel vector gives \(b\).
For \(i\notin E\), \(G D_i=0\) identically modulo each prime of the subsequence.
The matrix \(G(z_*)\) thus solves the constant system \(MS=I_a\), \(MD_i=0\) for \(i\notin E\), and also \(MD_i=0\) for \(z_i=z_*\) by (1).
A finite rational linear system soluble modulo arbitrarily large primes is soluble over \(\mathbb Q\), since after clearing denominators the ranks of its coefficient and augmented matrices stabilize away from finitely many primes.
This gives (2).
It does not require the exceptional polynomial to be nonzero at the target, or bound the height of the resulting rational matrix.

<a id="separation"></a>
## A consequence for probes at separated heights

For this consequence all probes \(S_{i,\ell}\) are nonzero integral \(r\times a\) matrices.
Take \(D_i\) as in the multi-alternative case of (2) and require (1) for every target in the list, with its own decoder.
Use the maximum entry norm at all places of \(\mathbb Q\), with the ordinary absolute value at infinity and \(|p|_p=p^{-1}\).
Suppose \(0=h_0<h_1<\cdots<h_N\), \(\zeta>0\), and for each \(1\le i\le N\)
\[
 \begin{split}
 \log\max_\ell\|S_{i,\ell}\|_\infty &\le3h_i,\\
 \sum_v\min_\ell\log\|S_{i,\ell}\|_v &\le-\zeta h_i,\\
 \zeta h_i &>3r h_{i-1}+\log(2^r r!).
 \end{split}                                                         \tag{9}
\]
Then the whole label list lies on a nonzero rational polynomial of degree at most \(r(B+1)\).
For \(f=1\) even counting repetitions,
\[
                              N\le r(1+rB).                           \tag{10}
\]

First take any increasing subsequence such that for each of its indices \(i\) there is a constant rational matrix mapping \(S_{i,1}\) to \(I_a\) and annihilating the \(D_j\) at all earlier selected indices and at \(i\).
The column span of selected differences must increase at every step.
Indeed let \(V\) be the earlier span, of dimension \(u<r\).
Some column of \(S_{i,1}\) lies outside \(V\) by the constant matrix.
If the columns of \(D_i\) lie in \(V\), choose \(u\) independent earlier columns, append that column of \(S_{i,1}\) and select \(u+1\) rows giving a nonsingular minor.
The cofactors on its last column, extended by zeros, give an integer row \(x\) annihilating \(V\) with \(xS_{i,1}\ne0\) and
\[
                   \|x\|_\infty\le u!\,(2e^{3h_{i-1}})^u.
\]
For \(u=0\) this uses a single coordinate.
All \(xS_{i,\ell}\) are then equal.
Apply the product formula to one common nonzero entry.
The finite norms are bounded by the local minima since \(x\) is integral, and the infinite norm costs at most the extra factor \(r\|x\|_\infty\).
Hence
\[
       0\le \log(r\|x\|_\infty)-\zeta h_i
           \le \log(2^r r!)+3r h_{i-1}-\zeta h_i<0 .
\]
This proves the increase, so at most \(r\) indices can be selected in such a subsequence.

Choose the latest remaining index as target, take its polynomial and matrix from (2), and remove that index and all remaining labels on its exceptional zero set.
Repeat until the list is exhausted.
Reversing the selected indices gives precisely the subsequence just considered.
The product of the selected exceptional polynomials and one factor \(Z_1-z_{i,1}\) per selected index proves the degree assertion.
Each repeated tuple occurs at most \(r\) times since its entire sublist satisfies the same constant-matrix condition by (2).
In one variable each removal therefore deletes at most \(1+rB\) indices, proving (10).

<a id="limits"></a>
## What the obstruction leaves open

The bound in (2) uses the number of rows itself.
A bound on the ratio of rows to columns allows both to grow and gives no uniform exceptional degree here.
Even for bounded \(r\), (9) may fail, and a multivariate list can lie on a low-degree hypersurface with arbitrarily many distinct labels.
The proof gives neither a converse to (2) nor a height estimate for a general equalizer.
It permits different input arrays at different \(T\), provided they are fixed before the unbounded sequence of certificate primes for that \(T\).
The single-target case with helper differences uses (2) alone unless the hypotheses of (9) and the all-target tests actually hold.
These statements constrain the proposed decoding operation and do not settle the [unrestricted positive Mahler gap](../tasks/Yin_T_G0002_v1.md#contract).

## Assessment history

### Decision bounded-rows-and-projection

| Field | Value |
| --- | --- |
| date | 2026-12-13T06:26 |
| status | proved |
| reason | Translation derivatives recover the constant coefficient span after stabilization in the stated range of weights. The determinant of the last-slot coefficients and subsequent Frobenius extraction keep the ratio of degree to index controlled. I adopt the projection statement and the bounded-row consequences, including the distinction between an exceptional hypersurface and a bounded list. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Constant matrix](#statement) | (1)–(10), ratio bounds, prime thresholds, all-target and single-target scopes. |
| argument | [Coordinates](#witt) | Ghost recursion and Witt operations, reduction, homogeneity and integer map. |
| argument | [Derivatives](#derivatives) | Formal translation, index and derivative ideals. |
| argument | [Projection](#projection) | (5) with the actual choice order and degree dependence. |
| argument | [Last slot](#columns) | Determinant, basis, derivative columns, multiplicities and constants. |
| argument | [Shortening](#shortening) | Frobenius coefficient extraction and the degree ratio through all steps. |
| argument | [Coefficient rows](#span) | Stabilization, derivatives of the normalized rows and recovery of the constant span. |
| argument | [Descent](#exceptional) | Common determinant, exceptional subset and rational solvability. |
| argument | [Separated heights](#separation) | Rank increase along the chosen subsequence, removals and bounds on the list. |
| argument | [Limitations](#limits) | Actual dependence on row count and limitations for several variables. |
| support | [Origins](#origin) | Ope26l and Ope26m at the cited passages for the model, comparison and method, with local derivations. |
| review | [R1674](../audits/reviews/Yin_R_G1674_v1.md#finding) | Independent whole proof including multiplicities, projection, stabilization and sources. |

## Current assessment

[Selected decision](#decision-bounded-rows-and-projection)
