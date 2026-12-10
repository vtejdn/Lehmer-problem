---
author: Yin
---

# Local tails on both inputs of a type IV Salem representation

<a id="input-tail"></a>
## Every signed cyclotomic correction of either input inherits a power-law tail

Let \(P,Q\) be a monic McKee–Smyth type IV pair with Salem output \(\tau\), and write \(\mu=\log\tau\).
For either \(J=P\) or \(Q\), let \(\rho>1\) be its exterior root and \(H\) its minimal polynomial.
For every signed ratio \(D\) of monic cyclotomic products put \(f_H=\log|HD|-\log\rho\) on the probability circle.
There are absolute \(c,\delta,\mu_0>0\) such that for \(0<\mu<\mu_0\),
\[
 \int_{\{|f_H|>c\max(\mu^{-1/2},\,1/(\mu\|f_H\|_1))\}}
                    |f_H|\,d\nu\ge\delta,\qquad
                      \|f_H\|_2\gg\mu^{-1/2}.                         \tag{1}
\]
The exterior input root, its degree, the other input and the cyclotomic factors in the witness are unrestricted.
In particular the near-one output would force failure of uniform integrability of the centered logarithms on each side, even after separately choosing its signed correction.

Write \(F=2(X-1)P-(X+1)Q=C_F R\), \(J=C_J H\), where \(R\) is the minimum of \(\tau\) and \(C_F,C_J\) are the [complete cyclotomic factors](Yin_C_G0914_v4.md#core-moments).
Use the signed correction \(D'=D C_F/C_J\) on \(R\), with centered output log \(f_R=\log|RD'|-\mu\).
The difference of the two centered logs is exactly
\[
               f_R-f_H=(\log|F|-\mu)-(\log|J|-\log\rho).
\]
It has absolutely bounded \(L^2\) norm.
Indeed the [complete arc counts](Yin_C_G0914_v5.md#transfer) give an absolute supremum bound on the centered counting primitive for the projected roots of \(F\) minus those of \(J\).
The [angular Hilbert identity](Yin_C_G0917_v2.md#angular), or its nonzero Fourier coefficients, identifies the difference of the projected logarithms with \(\pi\) times the Hilbert transform of that primitive.
The \(L^2\) isometry gives an absolute bound.
Each complete polynomial has exactly one positive reciprocal pair off the circle.
For such a pair \(r,r^{-1}\), its centered logarithm minus its projected logarithm is
\[
               2\log|1-r^{-1}e^{it}|-2\log|1-e^{it}|.
\]
The positive Fourier coefficients of \(\log|1-u e^{it}|\) are \(-u^j/(2j)\) for \(0\le u\le1\).
Parseval thus bounds the \(L^2\) norm of the displayed difference absolutely for every \(r>1\).
Adding the two pair errors proves \(\|f_R-f_H\|_2\le C_2\).

Apply the [crossing tests](Yin_C_G0909_v5.md#real-rows) to \(RD'\), with \(b=\mu\).
For \(\gg1/\mu\) indices \(n\) they give \(|B_nf_R|\ge1/16\), an absolute \(L^1\) bound for each \(B_n\), and \(\sum_n|B_n u|^2\le C_1^2\|u\|_2^2\).
At most \((32C_1 C_2)^2\) of these indices have \(|B_n(f_R-f_H)|>1/32\).
For sufficiently small \(\mu\) there remain \(\gg1/\mu\) indices with \(|B_n f_H|\ge1/32\).
Applying the joint bound to \(f_H\) gives the second assertion of (1).
If its absolute tail at level \(K\) has mass less than a sufficiently small absolute \(\delta\), every remaining test on the truncation \(u=f_H{\bf1}_{\{|f_H|\le K\}}\) has magnitude at least \(1/64\).
Consequently \(\|u\|_2^2\gg1/\mu\), whereas \(\|u\|_2^2\le\min(K^2,K\|f_H\|_1)\).
Choosing \(K\) as in (1) with sufficiently small \(c\) proves the first assertion.

<a id="sparse-inputs"></a>
## A gap from a sparse representation of one input

Suppose that for one input \(H\), some signed cyclotomic ratio \(D\) admits an identity
\[
                       H D=\gamma X^m A/B
\]
with \(A,B\) nonzero complex polynomials, \(\gamma\ne0\), \(m\in\mathbb Z\), and \(s\) nonzero terms in \(A,B\) combined.
Then every Salem output of this witness satisfies
\[
                              \log\tau\gg (1+s)^{-2} .                 \tag{2}
\]
Importantly, (2) constrains the output through either input alone.
The [direct sparse bound for the output](Yin_C_G0904_v223.md#statement) instead requires a sparse representation of the output itself.

To prove (2), discard zero roots from the two lists for \(A,B\).
The [sector bound for sparse polynomials](Yin_C_G0879_v1.md#angular-count) bounds the full centered arc count of their signed difference by \(O(s)\) on every arc.
This is the projected root measure for \(HD\) after subtracting its uniform mass, even if \(A,B\) have common factors.
Its mean-zero primitive is bounded in supremum norm by \(O(s)\).
The same Hilbert identity bounds its projected logarithm in \(L^2\) by \(O(s)\).
Passing to the centered actual log costs an absolute \(L^2\) error from the sole positive reciprocal pair, regardless of \(\rho\).
Thus \(\|f_H\|_2\ll1+s\), which gives (2) by (1) when \(\mu<\mu_0\).
Reducing the constant covers the remaining \(\mu\).

For example the [complete polynomial for graph Salem numbers](Yin_C_G0918_v3.md#graph) and the [graph Pisot seed construction](Yin_C_G0918_v3.md#limit) give such an \(H D\) with term count bounded in terms of the graph-number bound in those statements.
Every type IV output with any such number as one input therefore has a gap uniform in the other input and the full witness.

There are also actual type IV witnesses with an absolute term bound here while the exterior input roots and their degrees grow together.
For an integer \(A\ge2\), take \(f=X^3-A X^2-X+1\).
Its three roots lie in \((-1,0),(0,1),(A,A+1)\), and the rational root test makes it irreducible.
Write \(\theta\) for the Pisot root and \(f^*=X^3 f(1/X)\).
The product of the three root moduli equals one, so \(1/\theta\) is smaller than the positive compact root and \(f^*(\theta)>0\).
Use \(T_n=(X^nf-f^*)/(X-1)\), \(P=T_{n+1}\) and \(Q=(X-1)T_n\).
For each fixed \(A\), the [consecutive Pisot interlacing theorem](../audits/literature/MS12b/Yin_U002.md#ms12b-u002) gives the interlacing, with a unique exterior root \(\beta_n>\theta\) of \(T_n\) for large \(n\).
The polynomials are coprime because \(f,f^*\) are coprime, \(T_{n+1}-T_n=X^nf\), and \(T_{n+1}(1)=(n+1)f(1)+f'(1)-(f^*)'(1)\ne0\) eventually.
Since \(T_{n+1}(\theta)<0<T_{n+1}(\beta_n)\), the larger input root belongs to \(Q\).
The cleared polynomial is \((X-1)(X^n f+f^*)\), exactly as in the [fixed cubic witnesses](Yin_C_G0914_v5.md#actual-family).
For fixed \(A\), the circle map \(X^n f/f^*\) has angular derivative \(n+O_A(1)>0\) and winding number \(n+1\).
This gives \(n+1\) simple circle roots for \(X^nf+f^*\), of degree \(n+3\).
The sign at \(\theta\) and at a fixed point just below \(\theta\) gives a positive exterior root \(\tau_n\to\theta\) from below, with its inverse the remaining root.
For fixed \(A\), successive choices of \(n\) give distinct exterior roots for the plus family, since a repeated root \(z>1\) would force \(f(z)=f^*(z)=0\).
The same holds in the minus family for \(\beta_n\); the exterior roots there tend to \(\theta\) by evaluating at any fixed point just above \(\theta\).
Monic integral factors of bounded degree and bounded house form a finite set.
Thus the input and output exterior minima have degrees tending to infinity for fixed \(A\), and with degree greater than two these roots are Salem, since each minimum must contain the reciprocal root and its remaining roots lie on the circle.
Choosing \(n\) sufficiently large for each \(A\to\infty\) makes all three degrees grow with \(A\).
The two inputs satisfy the sparse hypothesis through \(X^{n+1}f-f^*\) and \(X^nf-f^*\), respectively, each having at most eight terms and a single noncyclotomic factor with multiplicity one.
This example has outputs tending away from one and illustrates the absence of an input radius or degree bound in (2).

## Assessment history

### Decision input-logarithmic-tail

| Field | Value |
| --- | --- |
| date | 2026-12-10T13:07 |
| status | proved |
| reason | The arc discrepancy and the real-pair tests transfer the output obstruction to each input and give the stated sparse-input gap. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Input logarithmic tail](#input-tail) | Input logarithmic tail. |
| argument | [Gap under a sparse representation of one input](#sparse-inputs) | Gap under a sparse representation of one input. |
| dependency | [Complete factors of inputs and output](Yin_C_G0914_v4.md#core-moments) | Complete factors of inputs and output. |
| dependency | [Complete arc counting estimate](Yin_C_G0914_v5.md#transfer) | Complete arc counting estimate. |
| dependency | [Quadratic and individual crossing tests](Yin_C_G0909_v5.md#real-rows) | Quadratic and individual crossing tests. |
| dependency | [Support bound for angular discrepancy](Yin_C_G0879_v1.md#angular-count) | Support bound for angular discrepancy. |
| dependency | [Consecutive Pisot interlacing](../audits/literature/MS12b/Yin_U002.md#ms12b-u002) | Consecutive Pisot interlacing. |
| review | [Independent review](../audits/reviews/Yin_R_G1176_v1.md#finding) | Verification of the fixed statement and the indicated arguments. |

## Current assessment

[Selected decision](#decision-input-logarithmic-tail)
