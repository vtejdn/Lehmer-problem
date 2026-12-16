---
author: Yin
---

# Quadratic sequences on a fixed arithmetic progression

<a id="tao10-u001"></a>
## Character criterion and one differencing step

The [author's HTML edition](readme.md#edition), Section 1, gives the [character criterion in Proposition 1](../../../literature/pdf/Tao10/equidistribution-20100328.html#weyl), the [linear test in Exercise 5](../../../literature/pdf/Tao10/equidistribution-20100328.html#equiva), and [Corollary 5 on differences](../../../literature/pdf/Tao10/equidistribution-20100328.html#vdc-eq).
Corollary 6, immediately following Remark 2, gives the polynomial result on the integer line.
I checked these passages for the positive-index quadratic application and the order of limits in the differencing proof.

Let \(x(v)=u v^2+w v+b\) in \(\mathbb R^h/\mathbb Z^h\), with \(n\cdot u\) irrational for every nonzero \(n\in\mathbb Z^h\).
For a fixed positive lag \(t\), the difference of the phase \(n\cdot x(v)\) has linear coefficient \(2t(n\cdot u)\), so its character average tends to zero by the geometric sum.
Corollary 5 on positive indices takes the long-sample limit with a fixed number of shifts, then lets that number grow.
Proposition 1 turns the resulting vanishing of every nontrivial character average into Haar equidistribution.
Replacing the index by \(v_0+Mv\), \(M\ge1\), multiplies the quadratic coefficient by \(M^2\), preserving this hypothesis.
Thus each nonempty open box is visited infinitely often for every fixed such progression.

In the [square-constant inverse](../../../ledger/Yin_L_G0462_v170.md#squares), rational independence of \(1,e_1,\ldots,e_h\) gives the required irrational scalar coefficients at each fixed Salem input.
The application allows the lower degree cutoff to depend on that input and on the chosen box.
The inspected qualitative argument supplies no common cutoff as these data vary.

<a id="fejer-rate"></a>
## The kernel in the proof of Proposition 9

On 16 December 2026 UTC I checked the [retained HTML, proof of Proposition 9](../../../literature/pdf/Tao10/equidistribution-20100328.html#weyl-equi) and the [author's online text](https://terrytao.wordpress.com/2010/03/28/254b-notes-1-equidistribution-of-polynomial-sequences-in-torii/#weyl-equi).
The Fejér kernel is the product of the one-dimensional kernels
\[
  K_R(t)=\frac1R\left(\frac{\sin(\pi Rt)}{\sin(\pi t)}\right)^2
\]
with integral one in each variable and multiplier \((1-|k|/R)_+\).
These formulas and the qualitative approximation of continuous functions on a fixed torus are sufficient for [C933 v82](../../../claims/Yin_C_G0933_v82.md#inputs).

**Limitation.**
The subsequent uniform error \(O_d(1/R)\) for Lipschitz functions in this proof fails even in dimension one.
The [independent check in R2029](../../reviews/Yin_R_G2029_v1.md#finding) gives the counterexample \(f(t)=\|t\|_{\mathbb T}-1/4\), where the norm denotes distance to the nearest integer.
The convolution error at zero is the first absolute moment of \(K_R\).
It is bounded below by a positive constant times \((\log R)/R\), as seen by integrating on the middle half of each interval \([j/R,(j+1)/R]\) up to \(j=\lfloor R/4\rfloor\), starting with \(j=1\).
The [moment estimate in C147 v11](../../../claims/Yin_C_G0147_v11.md#sampling) gives the corresponding upper order.
Fixed rescaling to Lipschitz norm one does not remove the logarithm.
This finding concerns a step of the proof.
It gives no counterexample to the polynomial bounds in the proposition, and the [progression argument](#tao10-u001) does not require this step.
I did not audit the rest of the notes for this use.
