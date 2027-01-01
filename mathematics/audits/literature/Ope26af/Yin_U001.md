---
author: Yin
---

# From short dyadic residues to a height bound over number fields

<a id="ope26af-u001"></a>
## The implication in Theorem 2.2

For Sheng Yin on 1 January 2027 UTC I checked the natural-language argument of [Paper I of 30 December 2026](readme.md#overview), [§§2.1–2.2, pp. 13–15](../../../literature/pdf/Ope26af--atc-2026-12-30.pdf#page=13), and [§2.5, pp. 16–19](../../../literature/pdf/Ope26af--atc-2026-12-30.pdf#page=16).
My scope is the implication from (2.2) to (2.3)–(2.4) for a given homogeneous extension, and the converse test at two.
I checked the argument in that scope through the treatment of the integer modulus, the two tails in the word expansions and the order of the auxiliary choices.
I also read the separate existence and extension passages on pp. 15–16 for their input boundaries.
This is a source inspection by the responsible research agent.
The construction of any such price, the rest of the theorem, and companion code are outside the proof assessment here.

Use natural logarithms and the Euclidean placements of the paper.
Write \(w\) for the width of the finite set of sites, with the normalization of a segment by its length.
The price is real on nonzero tensors, zero on nonzero one-site tensors, and \(-\infty\) on zero.
It adds on tensor products, respects grouping at each site and insertion of trivial legs, and does not increase under separate linear restrictions.
Thus nonzero scalar multiples have the same price.
For \(w>0\), \(\varphi=\exp(H/w)\) is subadditive on ordinary sums in a common format, by folding the full direct sum.
In particular a sum of \(l\) terms costs at most the maximum summand price plus \(w\log l\).
The price of the common diagonal of size \(l\) is \(w\log l\).
The price on any nonzero tensor is between zero and \(w\) times the logarithm of its number of entries, using extraction of one nonzero entry and expansion into simple tensors.

Take a rational price \(\tau\) as in the paper with homogeneous ordinary extension \(H\) on algebraic entries.
Homogeneity means that a positive common dilation of the sites multiplies the price by its factor.
Assume the following criterion at every rational test of positive width, with \(a\ge2\) integral and \(D\) an integral array.
For its entrywise centered residue \(T\) modulo \(2^a\) assume
\[
  0<\|T\|_2<2^{a-1}
             \quad\Longrightarrow\quad
  \exp(\tau(T)/w)\le 4a\exp(\tau(D)/w).                                 \tag{1}
\]
The bound on the Euclidean norm excludes individual ties.
Paper I cites [Rodgers's fixed-prime test](../Rod26/readme.md#criterion) here.
This inspection does not take that paper's product inequality as an additional hypothesis.

For a fixed nonzero tensor \(X\) over a number field \(F\), let
\(n_v=[F_v:\mathbb Q_{v|\mathbb Q}]/[F:\mathbb Q]\) and take \(\ell_v\) to be the logarithm of the Euclidean entry norm at infinity and of the maximum entry norm at a finite place, with \(|p|_v=1/p\) over \(p\).
Use \(h(X)=\sum n_v\ell_v(X)\).
Fix the placement, a finite set \(V\) of places, a discount \(\delta>0\) and \(a_v>0\) for \(v\in V\).
If for arbitrarily large common integers \(k\) there are \(F\)-arrays \(D_{v,k}\) in the format of \(X^{\otimes k}\) with
\[
 H(D_{v,k})\le k(H(X)-\delta),\qquad
 \ell_v(X^{\otimes k}-D_{v,k})\le k(\ell_v(X)-a_v),
\]
the conclusion is \(\sum_{v\in V} n_va_v\le h(X)\).
The approximants can vary with \(v\) and there is no denominator bound in the premise.
At zero width a price saving forces a zero approximant, incompatible with positive precision.
The argument below uses positive width.

<a id="denominators"></a>
## Common denominators after a single choice of power

Suppose the weighted sum is too large.
Extend to a finite Galois field \(L/\mathbb Q\) containing \(F\), repeating each test at all places over its original place.
The degree weights above a place add to its old weight and the entries keep their norms.
I use the [local degree sum](../The26b/Yin_U001.md#the26b-u001) and [valuation convention](../BGH21/Yin_U001.md#normalization), counting embeddings at infinity.
Write \(d=[L:\mathbb Q]\) and use the weights in \(L\) from now on.

Choose \(0<\rho<1\) small and then one sufficiently large available \(k\).
For \(m=kj\), at each selected place write \(X^{\otimes k}=D_v+E_v\).
In its \(j\)-th power keep the words with at least \(\rho j\) copies of \(D_v\) and call the sum \(Y_{v,m}\).
The price of \(E_v\) is at most \(kH(X)+w\log 2\).
Allowing for summation gives a discount per copy of \(X\) at least \(\rho\delta-2w(\log2)/k>0\).
The omitted words each contain more than \((1-\rho)j\) errors.
At a finite place neither the norm of \(D_v\) relative to \(X^{\otimes k}\) nor the norm bound for the sum needs an extra factor.
At infinity a factor \(2^j\) for each suffices.
The surviving rates \(b_v=(1-\rho)a_v-\mathbf 1_{v|\infty}2(\log 2)/k\) can be kept positive with \(\sum n_v b_v>h(X)\).
For unselected places use \(Y_{v,m}=0,\ b_v=0\).
Only the fixed \(D_v,E_v\) are used.
This gives log sizes \(O(m)\) from above at all embeddings and one integer to the power \(m\) clearing the denominators.

At infinity combine these approximants by approximating the coordinate idempotents of the product of the archimedean completions by elements of \(2^{-Am}\mathcal O_L\).
Rounding in a fixed integral basis gives error \(O_L(2^{-Am})\) at each place.
For a large fixed integer \(A\) the resulting array \(Y_m\) satisfies the required archimedean bounds within a factor two, using the exponential upper bounds just obtained and the finite list of fixed target exponents.
The sum costs \(O(1)\) beyond the maximum price.
Choose a fixed positive integer \(D\) clearing \(X\) and giving the common denominators \(D^m\) also for these new combinations.
Form
\[
       U_m=D^m(X^{\otimes m}-Y_m),\qquad
       B_{v,m}=D^m(Y_{v,m}-Y_m).
\]
They are integral in \(L\).
Subadditivity applied to \(X^{\otimes m}\) gives \(H(U_m)\ge mH(X)-w\log2\) for large \(m\), since the cost exponential of \(Y_m\) is then less than half that of \(X^{\otimes m}\).
In particular \(U_m\ne0\).
The \(B_{v,m}\) have a linear price saving.

<a id="ideal"></a>
## The multiplier and its volume

For finite \(v\mid p\) put \(c_v=b_v-\ell_v(DX)\ge0\), let \(e_v,f_v\) be the ramification index and residue degree, and put
\[
 \mathfrak a_m=\prod_{v\nmid\infty}\mathfrak p_v^{\lceil m c_v e_v/\log p\rceil},
 \qquad Q_m=N\mathfrak a_m.
\]
Only a fixed finite set of places can have positive exponent.
The rounding direction follows from the integer valuation of \(U_m-B_{v,m}\) being at least \(m c_v e_v/\log p\).
The Chinese remainder theorem combines the \(B_{v,m}\) with integral coefficients to give \(B_m\equiv U_m\bmod\mathfrak a_m\).
Reduce the coefficients in an integral basis modulo \(Q_m\), which annihilates \(\mathcal O_L/\mathfrak a_m\) by its order.
Thus the archimedean log sizes of \(B_m\) are bounded above by \(O(m)\), since \(\log Q_m=O(m)\).
The number of terms is fixed and hence the linear saving persists.

Write \(h_\infty=\sum_{v|\infty}n_v\ell_v\).
Since \(n_v=e_v f_v/d\) at the finite places, taking norms of ideals gives
\[
 \frac{\log Q_m}{d}-h_\infty(U_m)
   \ \ge\ m\left(\sum_v n_v b_v-h(DX)\right)-\log2\ \ge\ c_0m
\]
for a fixed \(c_0>0\) and large \(m\), by the product formula.
Here \(h_\infty(U_m)\ge0\) by integrality and a nonzero entry.
In particular the moduli tend to infinity.

I checked the volume argument on [p. 18](../../../literature/pdf/Ope26af--atc-2026-12-30.pdf#page=18) against the established lattice point theorem in [Sut18, Theorem 14.11, p. 3](../../../literature/pdf/Sut18.pdf#page=3) and [Corollary 14.13, pp. 5–6](../../../literature/pdf/Sut18.pdf#page=5).
These give a nonzero lattice vector when a symmetric convex measurable body exceeds \(2^d\) times the covolume, and the ideal covolume is a fixed field constant times the ideal norm in the same normalization.
I accept those standard statements at this scope after checking the lecture statements and the ideal covolume calculation.
The lecture refers the lattice point proof to an exercise, which I did not review.
The ideal \(Q_m\mathfrak a_m^{-1}\) is integral and has norm \(Q_m^{d-1}\).
Use intervals and disks at each place with radii
\[
             C_L Q_m^{1-1/d}
                        \exp(h_\infty(U_m))/\|\sigma U_m\|_2 .
\]
In multiplying the radii, count a complex pair twice.
The normalized volume is a positive field constant times \(C_L^d Q_m^{d-1}\), since the product of the denominators is \(\exp(dh_\infty(U_m))\).
Taking \(C_L\) large gives a nonzero \(\alpha_m\) in the ideal, so the new congruence is modulo \(Q_m\) and \(\|\sigma(\alpha_m U_m)\|_2\le C_L Q_m e^{-c_0m}\) at every embedding.
All \(\log|\sigma\alpha_m|\) are bounded above by \(O(m)\) because the individual log norms of \(U_m\) have linear upper bounds and nonnegative weighted mean.

<a id="trace"></a>
## Separation before tracing

The price of an individual conjugate of \(B_m\) need not have the same discount.
I checked the following argument on pp. 18–19, including the comparison with [Rodgers's auxiliary tensor](../Rod26/readme.md#trace).
On \(L\) there are finitely many distinct functions \(H\circ g\), with \(g\) ranging over the Galois group.
Choose one separating tensor for each pair.
In their product assign positive integral multiplicities avoiding ties between distinct functions.
For example using \(1,t,t^2,\ldots\) avoids finitely many nonzero polynomial equations for large positive integers \(t\).
Conjugate that product to a maximizer for \(H\) and clear denominators to get an integral tensor \(A\).
Then \(H(A)>H(gA)\) whenever \(H\circ g\ne H\) on this field, since right composition by the maximizing automorphism preserves distinctness.
For just one function take a unit.

Tensor both \(\alpha_m U_m,\alpha_m B_m\) with \(\lceil\varepsilon m\rceil\) copies of \(A\) to get \(U'_m,B'_m\).
First choose \(\varepsilon>0\) small so that the first tensor still has Euclidean norm \(o(Q_m)\) at all embeddings, with exponential margin.
Then use a fixed large dilation \(r\) on the auxiliary sites.
For every conjugation changing the price, the added saving is
\(r\lceil\varepsilon m\rceil(H(A)-H(gA))\), computed with the original auxiliary positions in parentheses.
The original price of \(gB_m\) has an upper bound \(O(m)\) from the number of entries at the original sites, independent of \(r\).
For conjugations preserving the price the previous linear saving suffices.
Hence \(H(gB'_m)\le H(U'_m)-c_1m\) for one \(c_1>0\) and all large \(m\).
The width \(w'\) of the union of the sites is fixed after \(r\) is chosen.
This order is essential since the size estimates on the entries are independent of \(r\).

Multiply by each member of an integral basis and take the ordinary field traces of both tensors.
The trace pairing is nondegenerate, since for each nonzero \(x\) one can pair with \(x^{-1}\) and get \(d\).
Thus the trace-dual basis recovers \(U'_m\) from its \(d\) traces.
One first trace \(U\) has price at least \(H(U'_m)-w'\log d\).
Its paired second trace \(B_0\) has price at most \(H(U'_m)-c_1m+w'\log d\), by summing the conjugates.
These integer arrays remain congruent modulo \(Q_m\), have \(\|U\|_2=o(Q_m)\) and \(\|B_0\|_2\le\exp(O(m))\), and satisfy \(\varphi(B_0)\le e^{-c_2m}\varphi(U)\) for some \(c_2>0\) at width \(w'\).

<a id="modulus"></a>
## Changing the modulus and checking the converse

On [p. 19](../../../literature/pdf/Ope26af--atc-2026-12-30.pdf#page=19) take \(M=2^{Cm}>Q_m\) for a fixed sufficiently large positive integer \(C\) so \(\|B_0\|_2=o(M)\).
Set \(j=\lfloor M/Q_m\rfloor\) and \(V_m=M(U-B_0)/Q_m+jB_0\).
The first summand is an integer multiple of \(M\).
We have
\[
  \frac{\|V_m\|_2}{M}
    \le\frac{\|U\|_2}{Q_m}+\frac{\|B_0\|_2}{M}<\frac12,
  \qquad
  \varphi(V_m)\ge\varphi(U)-\varphi(B_0)>0.
\]
The latter bound uses the expression of \(V_m\) as \((M/Q_m)U\) plus a rational multiple of \(B_0\).
It follows that \(V_m\) is precisely the centered residue of \(jB_0\).
Equation (1) gives \(\varphi(U)\le(4Cm+1)\varphi(B_0)\), contradicting the exponential saving.

Conversely, if (1) fails, let \(T\) be that centered residue and \(E=T-D\).
In \((D+E)^{\otimes an}\) keep the words with at least \(n\) occurrences of \(D\).
Their sum has cost exponential at most
\[
      3^{-n}\big(\varphi(E)+3\varphi(D)\big)^{an}
      \le 3^{-n}\big(\varphi(T)+4\varphi(D)\big)^{an}
      \le (e/3)^n\varphi(T)^{an}.
\]
Each omitted word uses at least \((a-1)n\) errors, each divisible by \(2^a\).
This gives a relative rate at two of at least \((a-1)\log 2+\ell_2(T)>h(T)\), by the strict bound at infinity and integrality at the other primes.
This contradicts the rational height implication at the singleton place two.

<a id="limits"></a>
## Scope of verification

I found the indicated proof of the two implications valid with the hypotheses just stated.
I used ordinary arithmetic of ideals in rings of integers, the product formula, the local degrees and the indicated lattice statements, without inspecting all their foundational proofs.
The dyadic estimate and a compatible homogeneous extension remain assumptions for the forward argument.
In particular I have not checked the full existence input from [the earlier construction](../Ope26y/Yin_U001.md#euclidean-product-formula), its [modular origin](../Ope26j/Yin_U001.md#ope26j-u001), the full scalar extension argument, invariance under congruent placements or construction of local laws in §3.
Nothing in the implication verifies (1) for an arbitrary rational geometric price.
