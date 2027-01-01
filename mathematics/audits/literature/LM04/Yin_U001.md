---
author: Yin
---

# Counting in one field and the normalization of the height

<a id="lm04-u001"></a>
## The statement needed for comparison

On 1 January 2027 UTC I inspected the [published edition](readme.md#edition) for Sheng Yin.
The [first page, (1.1)](../../../literature/pdf/LM04--published.pdf#page=1) defines a multiplicative height by a product of local maxima raised in total to the reciprocal field degree.
For a nonzero algebraic integer \(x\) in a number field \(K\) of degree \(d\), the nonarchimedean factors are one.
The stated archimedean convention counts a complex pair with weight two.
Thus the specialization is
\[
       H(x)^d=\prod_{\sigma:K\to\mathbb C}\max(1,|\sigma x|).
\]
Here each complex embedding occurs individually.

I read [Theorem 1 on p. 279](../../../literature/pdf/LM04--published.pdf#page=3) and verified its parameters and exponents on the rendered page.
For \(d\ge2,\ H\ge1\) and a fixed nonzero algebraic number \(\theta\), the article gives the upper bound \(68(d\log d)H^{2d}\) for the number of \(x\in K\) with \(H(\theta x)\le H\).
For \(\theta\in K\) the coefficient improves to \(31\), and for \(d=1\) the general prefactor is \(17\).
Taking \(\theta=1\) and \(H=\exp(T/(2d))\) puts the exponential part of the bound at \(e^T\).
I also read the proof's summation and the specialization to the unshifted count on [pp. 291–292](../../../literature/pdf/LM04--published.pdf#page=15).
I did not check the entire proof, its numerical lemmas or the later applications.

<a id="rational"></a>
## The sentence after (1.1)

On the rendered p. 277 the sentence after (1.1) says that the normalized height agrees with a positive rational argument.
Taken literally for every positive rational, this contradicts (1.1), since every factor of the defining product is at least one.
For example \(1/2<1\), whereas the usual projective height of \(1/2\) is two.
The product formula applied to the reciprocity of the two coordinates gives \(H(1/a)=H(a)\) for \(a\ne0\).
The product formula is also used in the text at [p. 287, §3](../../../literature/pdf/LM04--published.pdf#page=11).
For positive integers the equality in the sentence follows directly from the archimedean weights and the trivial finite factors.
This observation concerns the printed normalization sentence only.
I draw no objection to the counting theorem from it.
The project argument uses the embedding product for algebraic integers directly.

<a id="vandermonde"></a>
## The determinant estimate

On [p. 284](../../../literature/pdf/LM04--published.pdf#page=8) the authors explain the use of many nearby numbers in one embedding.
I checked the statement and argument of [Lemma 1, p. 285](../../../literature/pdf/LM04--published.pdf#page=9).
For \(N\) complex numbers in a disk of radius \(r>0\), translate and divide by \(r\).
The product of the pairwise distances then loses a factor \(r^{N(N-1)/2}\).
The rows of the Vandermonde matrix at the rescaled points have Euclidean norm at most \(\sqrt N\).
Successively removing orthogonal projections of the rows can only decrease their lengths and leaves the absolute determinant unchanged.
The bound for the original product is \(N^{N/2}r^{N(N-1)/2}\), including the case of repeated points where the determinant vanishes.

I use the determinant method as a source of the counting argument.
The needed tail estimate in a single order can use a direct partition and the integer norm, without the numerical constant in Theorem 1 or any assertion about the height of a nonintegral rational argument.
