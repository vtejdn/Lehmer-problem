---
author: Yin
---

<a id="ad07-u001"></a>
# Relative height over abelian extensions

<a id="theorem-1-3"></a>
## Unconditional Theorem 1.3

Let \(K\) be a number field of degree \(d\), \(L/K\) abelian, and \(\alpha\) a nonzero algebraic number of infinite multiplicative order.
Write \(D=[L(\alpha):L]\) and \(A=g(d)|\operatorname{disc}K|\), where \(g(d)=1\) if \(K/\mathbb Q\) admits a tower of normal steps and \(g(d)=d!\) otherwise.
For \(A>1\), Theorem 1.3 gives an absolute \(c>0\) such that
\[
 h(\alpha)\ \ge\ A^{-c}\,\frac{(\log\log(5D))^3}{D\,(\log(2D))^4}.
\]
Here \(h\) is the [absolute logarithmic Weil height](../Smy08/Yin_U001.md#smy08-height-normalization).
The source prints \(\Delta\) in the theorem and uses \(A=g(d)|\Delta|\) in §5.
Theorem 1.2 assumes GRH and Theorem 1.1 recalls the earlier exponent \(13\). [ESI preprint, manuscript pp. 2–4, 19–23](readme.md#edition)

In the last unramified case, the term containing the height in (4.16), as repeated on p. 22, is \(2(T+|\Lambda_2|)(T+\sum_{\mathfrak p\in\Lambda_2}p)D h(\alpha)\).
The bounds immediately following (4.16) therefore give a lower bound for \(D h(\alpha)\).
The printed display (5.26) drops the corresponding \(D\) in the denominator for \(h(\alpha)\).
Restoring it gives the bound in Theorem 1.3, together with (5.19) and (5.25). [End of §5](readme.md#edition)

<a id="rational-base"></a>
## The rational base

There is an absolute \(c_0>0\) such that, for every abelian extension \(L/\mathbb Q\) and every \(\alpha\) as above,
\[
 h(\alpha)\ \ge\ c_0\,\frac{(\log\log(5D))^3}{D\,(\log(2D))^4},
 \qquad D=[L(\alpha):L].
\]
The constant needs care because §2 uses \(\log|\operatorname{disc}K|\ge c_1d\), which fails at \(K=\mathbb Q\).
Literal substitution of \(A=1\) also fails numerically.
For \(\alpha=(1+\sqrt5)/2\) in \(L=\mathbb Q(\sqrt5)\), the height is \((\log\alpha)/2<0.241\), while the right side for \(D=c_0=1\) exceeds \(0.466\). [Theorem 1.3 and §2](readme.md#edition)

Apply the theorem with the fixed base \(K=\mathbb Q(\sqrt5)\), for which \(A=5\), and the abelian extension \(LK/K\).
For a finite \(L\), the tower law gives \(D/2\le D'=[LK(\alpha):LK]\le D\).
The ratio \(\log\log(5\max(1,D/2))/\log\log(5D)\) is positive for \(D\ge1\) and tends to one, so replacing \(D'\) by \(D\) costs at most an absolute factor.
For an infinite \(L\), the coefficients of the minimal polynomial of \(\alpha\) over \(L\) lie in a finite abelian subextension \(L_0/\mathbb Q\), and its irreducibility over \(L\) gives \([L_0(\alpha):L_0]=D\).
For \(L=\mathbb Q^{\rm ab}\) one can include \(K\) in \(L_0\), retain the exact degree \(D\) and use the prefactor \(5^{-c}\).
The numerical value of \(c\) is unspecified.
Theorem 1.3 is accepted within this scope after checking the statement, the discriminant exception, the power of each logarithm and the final height normalization.
The full determinant and ramification arguments were not independently reviewed.

<a id="fixed-base-estimates"></a>
## Final estimates at the quadratic base

For the application over \(\mathbb Q^{\rm ab}\), [R2860](../../reviews/Yin_R_G2860_v1.md#finding) raised two further issues in the last estimates of the [ESI version](readme.md#edition).
On 30 December 2026 UTC I checked the relevant definitions and bounds on manuscript pp. 13–16 and 19–23.
Here \(A=5,\ d=2,\ B=\log(2D),\ b=\log\log(5D)\), and \(C\) is the source's sufficiently large constant.
I retain the source's prime counts, determinant inequalities and ramification inputs at their previous scope.

On p. 21 the estimate before (5.22) gives \(A_\sigma\ge (b/(4d))\sum_{\mathfrak p\in\Lambda(\sigma)}1/e_{\mathfrak p}\).
Since the sum is at least \(1/E\) and \(E=\lfloor CdB/b\rfloor\), this gives
\[
             A_\sigma\ge \frac{b^2}{4 C d^2 B}.
\]
It does not give the printed denominator \(8d^2 B\) by this substitution for large \(C\).
The estimate suffices with \(C\) retained.
Indeed the lower bound for \(\lambda_\sigma\) on p. 21 and (4.12) give
\[
 \sum_{\sigma\ne{\rm Id}}\lambda_\sigma
     \ \ge\ \frac{b}{2 C^2 A d B}\,\frac{|\Lambda_1|}{2}
     \ \gg\ \frac{5^{C-\rho-3} B^2}{C^4 b^2} .
\]
This keeps the factor \(1/2\) from (4.12) in applying the lower bound for \(|\Lambda_1|\) on p. 20.
Here \(N=5^C B^3/b\) and \(b\le\log N\ll C A b\) by (5.18).
The weighted sum in (5.23) is therefore \(\gg 5^{C-\rho-3}B/C^5\), which absorbs \(c_4\log(ND)+B=O(CB)\) for sufficiently large \(C\).
The upper bound (5.24) and the determinant estimate still give (5.25) up to an absolute factor.

On p. 22 the hypothesis for \(\Lambda_2\) shows \(4\log N\) in the denominator.
When the lower bound for \(|\Lambda_1|\) on p. 20 fails, the split of \(\Lambda\) gives
\[
                    |\Lambda_2|\ge\frac{5^{-\rho}N}{4(\log N)^2}.
\]
This is exactly the threshold used in the lower bound following the repetition of (4.16).
The main term there is \(\gg C^2 5^{C-\rho+1}B^5/b^4\), whereas the subtracted term is \(\ll C 5^{C-\rho+1}B^5/b^4\).
After fixing \(C\), the difference is \(\gg B^5/b^4\).
The coefficient of \(D h(\alpha)\) on p. 23 is \(O(B^9/b^7)\) with this choice.
This gives \(D h(\alpha)\gg b^3/B^4\), retaining the degree factor discussed above.
The other two bounds (5.19) and (5.25) suffice because \(B/b\) and \(Bb\) have positive absolute lower bounds for \(D\ge1\).

The absolute constant in the rational-base assertion remains unspecified.
Its use in [C995 v1](../../../claims/Yin_C_G0995_v1.md#heights), [C147 v322](../../../claims/Yin_C_G0147_v322.md#orbit) and the earlier applications of the same relative height bound requires none of the larger intermediate numerical constants.
I found no change to the assertion used there.
An online check recovered [the ESI text](https://www.esi.ac.at/preprints/esi1848.pdf#page=22) but did not retrieve the institutional postprint for a new comparison of these displays.
A search for a correction to (5.22) with the authors' names and the theorem number gave no usable confirmation from the authors.
This calculation concerns the ESI version and the fixed quadratic base.
