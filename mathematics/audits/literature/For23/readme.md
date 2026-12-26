# Kevin Ford, Sieve Methods Lecture Notes

<a id="overview"></a>
## Unaudited discovery overview

Ford's [public course notes](https://ford126.web.illinois.edu/sieve2023.pdf) bear the heading *Spring 2023*.
The [retained PDF](../../../literature/pdf/For23.pdf#page=1) has 131 pages with matching printed and PDF numbers.
The date of this revision is unclear, since reference [143] on [p. 131](../../../literature/pdf/For23.pdf#page=131) lists a 2024 publication.
I found no printed contents list in the extracted text or page thumbnails and no PDF outline.
I read the opening discussion and selected definitions, statements, examples and proof steps below, checking the prime estimates, sieve bounds and admissible tuple exercise against rendered pages.
I did not verify the proofs, assess historical priority or adopt any theorem as a proof input.

<a id="primes"></a>
## Mertens' product and the weighted prime sum

In the Eratosthenes example, [§1.7.1, pp. 5–6](../../../literature/pdf/For23.pdf#page=6), Ford applies **Mertens' product theorem** in the form
\[
 x\prod_{p\le\sqrt x}(1-1/p)\sim 2e^{-\gamma}x/\log x .
\]
The actual count of survivors is \(1+\pi(x)-\pi(\sqrt x)\sim x/\log x\).
The difference illustrates the dependence of divisibility events at this cutoff.

**Mertens' first theorem** concerns the weighted sum \(A(y)=\sum_{p\le y}(\log p)/p=\log y+O(1)\).
[Theorem 5.1 on smooth numbers](../../../literature/pdf/For23.pdf#page=54) estimates how many positive integers up to \(x\) have every prime factor at most \(y\), for \(x\ge10\) and \(\log x\le y\le x\).
Put \(u=\log x/\log y\).
For \(1-\log u/\log y\ge2/3\), Ford invokes Mertens' bounds [after (5.7) on p. 56](../../../literature/pdf/For23.pdf#page=56) to obtain
\[
 \sum_{p\le y}\frac1p+\frac{u}{\log y}A(y)\le\log\log y+O(u+1).
\]
For the weighted sum this step needs only \(A(y)\ll\log y\).
The partial summation on [p. 50](../../../literature/pdf/For23.pdf#page=50) compares \(\kappa(\log p)/p\) with \(g(p)\log p\) under the interval hypothesis [(4.7) of Theorem 4.4](../../../literature/pdf/For23.pdf#page=47).
Neither passage supplies a proof of the bounded error in the first theorem.

<a id="sieve"></a>
## Counting survivors

[Section 1.2](../../../literature/pdf/For23.pdf#page=1) defines the sifting function \(S(\mathcal A,z)\) as the total mass times the probability of avoiding all events \(\mathcal A_p\) for primes \(p\le z\).
These events can specify [forbidden residue classes](../../../literature/pdf/For23.pdf#page=3).
For squarefree \(d\), Ford writes the mass of the intersection over \(p\mid d\) as \(A_d=Xg(d)+r_d\), with \(X\) approximating the total mass, \(g\) multiplicative and \(0\le g(p)<1\).
[Sections 1.5–1.6](../../../literature/pdf/For23.pdf#page=5) relate the product \(V(z)=\prod_{p\le z}(1-g(p))\), sifting dimension and level of distribution.

The [Brun–Hooley sieve](../../../literature/pdf/For23.pdf#page=16) truncates inclusion–exclusion separately in groups of primes.
Under the interval product bound \((\Omega)\) with bounded parameters, [Theorem 2.4](../../../literature/pdf/For23.pdf#page=18) bounds \(S\) above by \(O(XV(z))\) plus the sum of \(|r_d|\) over squarefree \(d\le z\).
Under the same condition the [fundamental lemma, Theorem 3.6(b)](../../../literature/pdf/For23.pdf#page=38) gives \(S\sim XV(z)\) when \(\log D/\log z\to\infty\) and the analogous sum through \(D\) over squarefree \(d\) supported on primes up to \(z\) is \(o(XV(z))\).
[Theorem 3.5](../../../literature/pdf/For23.pdf#page=36) treats a fixed admissible tuple of distinct irreducible integer polynomials with positive leading coefficients.
Its upper bound for simultaneous prime values allows constants depending on the polynomials.
Ford leaves the lower bound for almost prime values to [Exercise 3.1](../../../literature/pdf/For23.pdf#page=42).

[Selberg's sieve, (4.1)–(4.5)](../../../literature/pdf/For23.pdf#page=43) squares a divisor sum supported through \(\sqrt D\) and diagonalizes the resulting quadratic form.
For \(z\ge2\) and \(D\ge1\), [Theorem 4.1](../../../literature/pdf/For23.pdf#page=45) gives the upper bound
\[
 S(\mathcal A,z)\le \frac{X}{J}+\sum_{\substack{d\in\mathcal P(z)\\ d\le D}}3^{\omega(d)}|r_d|,
 \qquad J=\sum_{\substack{d\in\mathcal P(z)\\ d\le\sqrt D}}\prod_{p\mid d}\frac{g(p)}{1-g(p)}.
\]
Here \(\mathcal P(z)\) consists of the squarefree positive integers with all prime factors at most \(z\), and \(\omega(d)\) counts distinct prime factors.

<a id="avoidance"></a>
## Joint avoidance and interval length

An [admissible tuple](../../../literature/pdf/For23.pdf#page=7) of distinct shifts misses at least one residue class modulo every prime.
[Exercise 4.4, p. 53](../../../literature/pdf/For23.pdf#page=53) asks for lower and upper bounds of \((1+o(1))x/\log x\) and \((2+o(1))x/\log x\) on the maximum size in \([0,x]\).
Ford cites the exercise on [p. 78](../../../literature/pdf/For23.pdf#page=78) for the lower bound \((1/2+o(1))k\log k\) on the diameter of \(k\) such shifts.
For the zero residue class, [Theorem 3.7(i), p. 40](../../../literature/pdf/For23.pdf#page=40) bounds the count of integers in \((x,x+y]\) with no prime factor at most \(z\) by \(O(y/\log z)\), uniformly for \(x\ge0\) and \(2\le z\le y\).
Applying this to polynomial resultants would require control of the number of distinct values in a common interval.
To sieve the indices instead, one would need a separate argument showing which residue classes they miss.

Later topics include [shifted primes](../../../literature/pdf/For23.pdf#page=60), [bounded gaps](../../../literature/pdf/For23.pdf#page=78), [Jacobsthal's function and interval coverings](../../../literature/pdf/For23.pdf#page=103), and [random models of primes](../../../literature/pdf/For23.pdf#page=119).
For at most \(\log x\) distinct integers in \([-x^2,x^2]\), [Lemma 8.4, pp. 105–106](../../../literature/pdf/For23.pdf#page=105) estimates the probability of joint survival when one forbidden class is chosen independently and uniformly for each prime in the set \(\mathcal S\) on p. 103.
It gives no such independence for classes prescribed by a polynomial.
The final two subsections [§§9.3–9.4](../../../literature/pdf/For23.pdf#page=126) contain only placeholders.
