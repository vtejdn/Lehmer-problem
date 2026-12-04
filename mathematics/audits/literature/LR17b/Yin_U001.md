---
author: Yin
---

<a id="lr17b-u001"></a>
# A spectral bound uniform over a finite set of divisibility indices

In the [retained edition](readme.md#edition), Theorem 5 gives a maximal \(L^2(\mathbb R/\mathbb Z)\) bound for dilates of a fixed mean-zero periodic function with Fourier coefficients \(O(1/|j|)\), \(j\ne0\).
For distinct positive integer dilations \(d_1<\cdots<d_h\), its right side is \(O_f((1+\log\log(3h))^2\sum_{i\le h}|v_i|^2)\) for coefficients \(v_i\).
Take only the full sum from the maximum and use \(f(x)=\{x\}-1/2\), whose nonconstant coefficients are \(-1/(2\pi i j)\).
Orthogonality gives \(\int f(ax)f(bx)\,dx=\gcd(a,b)^2/(12ab)\), since the matching nonzero harmonics have indices \(bj/\gcd(a,b),aj/\gcd(a,b)\).
Thus the unnormalized matrix \((\gcd(d_i,d_j)^2/(d_i d_j))_{i,j}\) has operator norm \(O((1+\log\log(3h))^2)\), independently of the largest dilation.
The first few cardinalities are covered by the entrywise bound one.
I checked the mean-zero normalization, the complete statement of Theorem 5 and the above specialization.
Equation (4) on page 3 prints an additional factor \(1/k\); the stated specialization uses Theorem 5 directly.
The proof of the maximal inequality was not re-examined. [Theorem 5](../../../literature/pdf/LR17b--arxiv.pdf#page=5)
