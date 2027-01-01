# Distances between two distributions

<a id="overview"></a>
## Unaudited discovery overview

On 1 January 2027 UTC I read the abstract, outline, opening discussion and the start of §2 of the [journal article](https://doi.org/10.1016/j.jspi.2013.03.018) for Sheng Yin.
The [author copy](../../../literature/pdf/SR13--published.pdf) has one cover leaf followed by the printed pages 1249–1272 on PDF pages 2–25.
The article develops energy statistics, also called E-statistics, using distances between observations.
The introduction and contents on pp. 1249–1250 point to tests of distributional fit, comparison of samples, clustering, distance correlation and independence.
On p. 1251 Definition 1 takes the difference between twice an expected cross distance and the two expected within-sample distances.
For independent random vectors with finite first moments, Proposition 1 represents this difference by an integral of a squared difference of characteristic functions with a radial weight.
The statement gives nonnegativity and the equality condition of identical distributions.
I have not checked the proof of that proposition or the later applications.

<a id="real"></a>
## Attribution of the one-dimensional identity

I checked the displayed identity immediately before equation (2.3) on [printed p. 1251, PDF p. 4](../../../literature/pdf/SR13--published.pdf#page=4), including its factor two, against the rendered page.
For independent real random variables of finite first moment the energy distance in the convention of this article equals twice the integral over the real line of the squared difference of their distribution functions.
The copies used for each within-sample expectation are independent with the respective law.
For finite distributions the identity follows by integrating the squared difference of the two tail probabilities, or equivalently by subtracting the within-sample indicator costs from twice the cross cost at each threshold.
The article points back to earlier work of Székely for that formula.
I did not inspect the earlier references.
