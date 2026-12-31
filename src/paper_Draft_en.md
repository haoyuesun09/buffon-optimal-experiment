# Optimal Design of Buffon's Needle Experiment: Linearity of Expectation, a Domination Theorem, and Stereological Applications

## Abstract

Buffon's needle (1777) is the common ancestor of geometric probability and the Monte Carlo method. The question behind this paper began with a pizza: slicing one through its center gives a fan of diameters, which called to mind the ancient "circle-cutting" idea of approximating $\pi$ by inscribed polygons and prompted a simple guess, what if those diameters were treated as Buffon needles thrown at regularly spaced angles rather than at random? That observation at a dinner table grows into a systematic study of experimental design. We first give a unified short proof of the Buffon crossing formula and Barbier's noodle theorem via linearity of expectation. We then recast the needle-throwing experiment as an *optimizable statistical experiment*: for the two natural estimators of $\pi$, classic crossing counting and angle averaging, we derive exact variance formulas valid for every needle ratio $r=L/d$, including the multi-crossing regime $L>d$. A domination theorem is proved: **the angle-average estimator is never worse in variance than any crossing-counting estimator, long needles only approach, and never beat, it asymptotically.** We further show that antithetic sampling is strictly useless for the angle-averaged estimator, and that control variates are circular in this model (an oracle mean yields variance reduction, while any data-driven pilot is provably worse than plain counting). We also characterize the **full distribution** of the crossing count: its variance-to-mean ratio undergoes an "under-dispersion → over-dispersion" phase transition at the unique threshold $r_*\approx 6.44$ (so the Poisson approximation is valid at a single point only), and the angle-averaging estimator is shown to attain the Cramér–Rao lower bound: it is **absolutely optimal** among all methods that estimate $\pi$ from angles. When angles can be designed, stratification turns the problem into numerical integration: the closed form $\hat\pi_{\text{strat}} = N\sin(\pi/N)$ with error $-\pi^3/(6N^2)$ shows that the optimal Buffon experiment rediscovers Archimedes' polygonal approximation of $\pi$. Finally, we transfer the crossing-counting idea to stereology, presenting the length-estimation formula $L = (\pi/2)\,d\,I$. The formula is validated on five digital specimens of known true length (circle, sinusoid, random curve, Koch fractal, leaf-vein network) for unbiasedness, isotropy requirements and error scaling, and three home-lab verification experiments are designed. Section 3.8 extends the whole analysis to the orthogonal grid (Buffon–Laplace): the counting estimator's variance floor drops from $2.3065/N$ to $0.0943/N$ (a factor 24.5), and the offset-grid family $\hat\pi(\delta)=N\sin(\pi/N)/\cos(\pi(2\delta-1)/N)$ is shown to have a closed form; the Archimedean midpoint grid is **not** design-optimal: Gauss-type offsets $\delta_\pm=(1\pm1/\sqrt3)/2$ annihilate the $N^{-2}$ leading error, reaching $O(N^{-4})$. Section 3.9 addresses the uniformity assumption implicit throughout: direction-biased throwing biases both estimator families **simultaneously** by the same factor $2/\mu_f$; the bias is driven only by the even cosine harmonics of the throwing density (odd harmonics and sine terms are non-identifiable), a corrected estimator built from angle-sample moments cuts the bias by 2–3 orders of magnitude, and the orthogonal grid is exactly immune to first-order anisotropy. Locking the needle at a fixed angle gives $\hat\pi\to2/|\sin\alpha|$ with a unique unbiased angle $\alpha^*=\arcsin(2/\pi)\approx39.54^\circ$ (Proposition 3.22), the dual of fixed-direction stereological slicing. Section 4.5 lifts the length formula to three dimensions: a segment thrown against parallel planes has expected crossing count **exactly $L/(2d)$**: π disappears, and the dimensional constant $c_n=\Gamma(n/2)/(\sqrt\pi\,\Gamma((n+1)/2))$ reveals π as a trace of planar probe geometry (rational in odd dimensions), and 3D anisotropy enters only through even Legendre moments and is correctable from tangent-vector moments (Theorem 4.6, Table 4.4). The results are meant for anyone who measures length by counting: stereologists and pathologists working on sections, materials scientists measuring porosity, and teachers who would rather optimise a needle experiment than merely repeat it.

**Keywords**: Buffon's needle; geometric probability; Monte Carlo; variance analysis; domination theorem; Archimedes' polygonal method; stereology

---

# Chapter 1  Introduction and Background

## 1.1 Motivation

A pathologist holds a stained section of muscle and asks a question that sounds easy: how long are all the capillaries in it? Nobody can unwind a capillary network, so she does something else, lays a grid over the section, counts the places where vessels cross the grid lines, and multiplies by a constant. The arithmetic takes seconds. The question underneath it does not: **how accurate is that number, and what experiment would make it as accurate as possible?**

That is the question this paper answers, for the oldest experiment in the subject. The route here, however, did not start from the literature. It started at a dinner table and in front of a short video. Slicing a pizza through its center produces a fan of diameters all meeting at one point, and a video I watched showed someone approximating a circle by inscribed triangles and polygons with trigonometry, the ancient "circle-cutting" idea of exhausting the circle (Archimedes' polygonal method, known in Chinese as *gēyuán shù* and carried to extraordinary precision by Zu Chongzhi). The two images collided: if *those* pizza diameters were treated as Buffon needles, thrown not at random but at **regularly spaced angles**, would a new special constant appear, some numerical coincidence hiding in the angles?

That innocent question turned out to contain the whole paper. Regular angles are exactly the stratified design of Section 3.4.2, whose closed form $N\sin(\pi/N)$ *is* Archimedes' polygonal approximation of $\pi$: the pizza cut through its center and the ancient circle-cutting video turned out to be the same experiment seen twice. Pushing the question one step further (Section 3.8) shows that the obvious equally spaced grid is not even optimal, and uncovers the Gauss offsets $\delta_\pm=(1\pm1/\sqrt3)/2$ that cancel the leading error and reach $O(N^{-4})$. A special value did appear, just not the one I expected. Asking why $\pi$ appears in the probability formula at all then led to the deeper pivot of this study: the core object is not estimating $\pi$ but measuring curve length by counting crossings (Chapter 4).

*Author's note on the origin of the question.* I record this chain of everyday observations, a pizza cut through its center, a short video on circle-cutting, and the guess that regularly spaced needles might produce a special constant, not as a bibliographic citation but as part of the intellectual history of the work. The formal sources are given in Section 1.2 and References; the observation itself is mine.

Buffon's needle problem is a classic question proposed in 1777 by the French naturalist Georges-Louis Leclerc, comte de Buffon, in his *Essai d'arithmétique morale*: on a plane are drawn infinitely many parallel lines at uniform spacing $d$, a needle of length $L$ (assume $L\le d$) is dropped at random, what is the probability that the needle crosses one of the lines? Buffon's answer is

$$P = \frac{2L}{\pi d}.$$

Inverting the formula yields an estimator of $\pi$: with enough trials, the observed frequency of crossings converges to the value of $\pi$. This result is widely acknowledged as **the founding ancestor of the Monte Carlo method**, nearly two centuries before the name was formally established in the mid-to-late 1940s by Ulam, von Neumann and Metropolis (the foundational methodological paper is Metropolis & Ulam, 1949).

This study grew out of an intuitive question asked in a high-school classroom: "Why does $\pi$ appear in the probability formula?" Pursuing that question led me to dissect the geometric structure and probabilistic essence of the problem, and ultimately to the key insight: **the true core of the problem is not "how to estimate $\pi$," but "how to measure curve length by counting random crossings."**

Guided by this insight, the paper makes four contributions around Buffon's needle:

1. A re-derivation of the Buffon crossing formula via **linearity of expectation**, clarifying its relation to Barbier's (1860) Buffon's noodle theorem;
2. A systematic **variance comparison and experimental-design study** of two Monte Carlo estimators, with concrete recommendations for the optimal experimental configuration;
3. A distribution-level characterization of the crossing count: the **over-dispersion phase transition** (critical ratio $r_*\approx 6.44$) and the **Cramér–Rao optimality** of the angle-averaging estimator;
4. A transfer of the same ideas to the real-world application of **stereology**, with the crossing-count length formula validated by digital experiments and home-lab verification schemes.

---

## 1.2 Historical Context and Literature

Buffon first posed the needle problem and offered a solution in 1777. Laplace (1812) gave a more rigorous derivation and extended it to the orthogonal grid (the Buffon–Laplace problem). Barbier (1860) proved, by a purely geometric argument free of integration, that the expected number of crossings of *any* rectifiable curve depends only on its length, Buffon's noodle theorem, and deduced from it the perimeter formula for curves of constant width (Barbier's theorem).

Throughout the 19th and early 20th centuries, Wolf (1850), Smith (1855), Fox (1884) and Lazzarini (1901) reported needle-throwing experiments to estimate $\pi$ (historical data compiled by Gridgeman, 1960). Lazzarini reported the value 3.1415929 from 3408 throws: exactly the rational number $355/113$. Gridgeman (1960) exposed the tell-tale human traces: since $3408=213\times16$, one "hits" $355/113$ exactly by stopping the experiment at the first moment when the intersection count equals $1808=16\times113$, an honest run achieving this has vanishingly small probability, as Badger (1994) quantified. The episode is now a classic case study of optional-stopping bias in scientific methodology, and a reminder that the statistical properties of the Buffon experiment deserve rigorous analysis.

The roots of stereology lie in 19th-century quantitative petrography (Delesse, 1848), Smith and Guttman (1953) brought Buffon-style random line probes into the section analysis of three-dimensional structures, obtaining

$$B_A = \frac{\pi}{2}\, I_L,$$

where $B_A$ is boundary length per unit area and $I_L$ is the number of intersections per unit length of probe line. Cruz-Orive (1997) gives a systematic treatment of total length and area estimation for single objects.

Since then the subject has become routine in quantitative pathology and neuroscience: design-based stereology has textbook treatments (Baddeley and Vedel Jensen, 2005; Mouton, 2011; West, 2012), workflow guidance written for pathologists (Schmitz and Hof, 2005; Brown, 2017), and a spatial-statistics formulation in which probes are point processes (Baddeley, Rubak and Turner, 2015). What this literature takes for granted is that the probe is **random and isotropic**; how accurate the resulting estimate is, and which design would make it most accurate, is usually left to rules of thumb. In parallel, the statistics of simulation has its own mature theory: optimal design (Kiefer, 1959; Pukelsheim, 2006), quasi-Monte Carlo (Niederreiter, 1992; Dick, Kuo and Sloan, 2013; Giles, 2015) and general Monte Carlo methodology (Kroese, Taimre and Botev, 2011; Owen, 2013), but these tools are rarely brought to bear on the classical geometric-probability estimators that they could sharpest improve. The present paper sits in that gap.

---

## 1.3 Structure of the Paper

- Chapter 2 re-derives the Buffon crossing formula by linearity of expectation and states Barbier's extension;
- Chapter 3 introduces the two Monte Carlo estimators and carries out the systematic variance comparison and optimal-design study;
- Chapter 4 presents the stereological application and home-lab verification methods;
- Chapter 5 concludes with limitations and outlook.

Read as a sequence of questions rather than chapters, the paper asks three:
1. **Which estimator is better, and by how much?** Sections 3.2–3.3 and Theorem 3.3: the angle-averaging estimator dominates every counting estimator, and the gap never closes, Theorem 3.11 adds that it attains the Cramér–Rao bound.
2. **What does the error actually look like?** Section 3.7 gives the exact distribution of the crossing count and locates a phase transition at $r_*\approx6.44$, where the Poisson approximation is exact, and nowhere else.
3. **What design makes the error smallest?** Section 3.8 shows that a second family of lines lowers the variance floor $24.5$-fold and that a two-parameter offset family reaches $O(N^{-4})$, Section 3.9 asks what happens when the throwing itself is not uniform.

![Figure 1.1 The architecture of the paper](plot_framework.png)

Figure 1.1: the eight pieces of the argument and how they connect, blue, theory and optimality, purple, distributional results, green, design and robustness, orange, application. Chapter 4 carries the same toolkit back to measurement, including the three-dimensional plane-probe version of Section 4.5.

---

## 1.4 Contributions and Novelty

This paper does not claim a new theorem about $\pi$, rather, it makes verifiable increments within the Buffon framework. The following table maps each item against the state of the literature, making the boundary of novelty explicit:

| # | Topic | Status in the literature | Increment of this paper |
|---|---|---|---|
| 1 | Proof via linearity of expectation (Ch. 2) | Classical: Buffon (1777), Barbier (1860) | A pedagogical re-proof serving as the paper's single tool, not claimed as novel |
| 2 | Exact long-needle ($L>d$) variance and the Domination Theorem 3.3 | Textbooks and popular accounts stop at $L\le d$; for $L>d$ a Poisson approximation is customary | The all-$r$ exact identity $N\mathrm{Var}_{\text{classic}} = N\mathrm{Var}_{\text{clean}} + (\pi^2/2r)^2 R(r)$; the angle-averaging estimator dominates uniformly and long needles can only approach, never overtake, correcting the widespread "longer is better" intuition |
| 3 | Full distribution of the crossing count and the over-dispersion phase transition (Lemma 3.7, Theorem 3.9) | The distribution and dispersion of crossings on a periodic line grid are, to our knowledge, not spelled out in full anywhere | Conditional two-point law + closed-form PMF; a phase transition in which the dispersion crosses 1 at the unique threshold $r_*\approx6.4403$; the Poisson approximation valid at a single point only |
| 4 | Optimality of the angle-averaging estimator (Theorem 3.11) | "Angle averaging is better" has been folk knowledge | Proof that it is the unique UMVU within the robust unbiased class and attains the Cramér–Rao bound: absolute optimality |
| 5 | Negative theorems on variance reduction (Lemma 3.4, Theorem 3.6) | The literature presents variance reduction mostly through success stories | Proofs that antithetic sampling is strictly harmful and that control variates are "circular with an oracle, a sure $\sqrt2$ loss with a pilot", funneling the design space onto a single viable path |
| 6 | Stereology connection (Sections 4.1, 4.3) | $L=\tfrac\pi2 dI$ is a standard formula | An exact theory of the fixed-orientation bias $(\pi/2)\,\mathrm{TV}_y/L-1$ with digital validation; the $\mathrm{sd}\propto1/\sqrt J$ error scaling; a theoretical account of the "multiple slicing directions" practice of stereology |
| 7 | Buffon–Laplace complete solution and design principle (Section 3.8) | The Buffon–Laplace probability is classical; the estimator variance floor and the optimal designable-grid offset are not treated systematically | The grid identity and double domination (Theorem 3.13): floor $2.3065/N\to0.0943/N$ (24.5×), consistent with 3.11; offset-family closed form $\hat\pi(\delta)=N\sin(\pi/N)/\cos(\pi(2\delta-1)/N)$: the Archimedean midpoint is **not** optimal; $\delta_\pm$ are the unique $O(N^{-4})$ designs (Propositions 3.15–3.16, Figure 3.3) |
| 8 | Anisotropic throwing (Section 3.9) | Uniformity of the throwing angle is assumed without examination in almost all treatments | Both estimator families share the identical bias factor $2/\mu_f$ (Theorem 3.17); bias is driven only by even cosine harmonics, odd and sine terms being non-identifiable (Lemma 3.18, Theorem 3.19); an angle-moment correction cuts bias by 2–3 orders of magnitude (Theorem 3.20), and the orthogonal grid is exactly immune to first-order anisotropy (Proposition 3.21) |
| 9 | Locked orientation and the unique unbiased angle (Section 3.9.1) | The extreme case of a fully directional throw is not covered by perturbative anisotropy analyses | $\hat\pi\to2/\lvert\sin\alpha\rvert$ for every $r$, with the unique unbiased angle $\alpha^*=\arcsin(2/\pi)\approx39.5402^\circ$ (Proposition 3.22, Table 3.10, Figure 3.7); randomising aim or spin restores unbiasedness; the reciprocal bias ratio identifies fixed-direction stereological slicing as the dual problem |
| 10 | Three-dimensional probe and the disappearance of $\pi$ (Section 4.5) | The classical 3D Buffon problem gives the mean crossing count; the role of $\pi$ across dimensions and the anisotropic correction are less developed | A segment thrown against parallel planes has expected crossing count exactly $L/(2d)$, with the dimensional ladder $c_n=\Gamma(n/2)/(\sqrt\pi\,\Gamma((n+1)/2))$ showing $\pi$ is a trace of planar probe geometry (rational in odd dimensions); 3D anisotropy enters only through even Legendre moments and is correctable from tangent-vector moments (Theorem 4.6, Table 4.4) |

In one sentence: this paper rebuilds Buffon's needle from an antique $\pi$ game into a **rigorously optimizable statistical experiment**, characterized on three ascending levels, relative optimality (Theorem 3.3), the distributional level (Theorem 3.9), and absolute optimality (Theorem 3.11), closes the remaining paths with two negative theorems, extends the analysis to non-uniform and locked throwing and to three dimensions, and connects the same tool to real measurement (stereology) with quantitative validation. Every claim is backed by fixed-seed, one-click reproducible scripts (Appendix A).

---

# Chapter 2  Buffon's Needle and Barbier's Theorem via Expectation

## 2.1 Setup

On the plane lie infinitely many parallel lines at spacing $d$. A needle of length $L\le d$ is dropped at random. Its position is fully described by two random variables:

- $y$: the **perpendicular distance** from the needle's **center** to the nearest line, with $y\in[0,\,d/2]$;
- $\theta$: the **angle** between the needle and the direction of the lines, with $\theta\in[0,\,\pi/2]$ (by symmetry this range suffices).

The throw is assumed **uniformly random**: $y\sim\mathrm{U}[0,d/2]$, $\theta\sim\mathrm{U}[0,\pi/2]$, independent.

## 2.2 The Crossing Criterion

The needle crosses the nearest line if and only if the center's distance to that line does not exceed the vertical half-projection of the needle:

$$y \le \frac{L}{2}\sin\theta.$$

For fixed $\theta$, a crossing occurs exactly when the center falls in a *hitting interval* of length $\frac{L}{2}\sin\theta$. Since $y$ is uniform on $[0,d/2]$, the conditional probability is

$$P(\text{cross}\mid\theta) = \frac{L\sin\theta}{d}.$$

## 2.3 Derivation by Expectation (Core)

Averaging over $\theta$ gives the total crossing probability:

$$P = \frac{1}{\pi/2}\int_{0}^{\pi/2} \frac{L\sin\theta}{d}\,d\theta
= \frac{2L}{\pi d}\cdot\Big[-\cos\theta\Big]_{0}^{\pi/2}
= \frac{2L}{\pi d}.$$

An equivalent formulation uses **linearity of expectation**: for each needle $i$ let $I_i\in\{0,1\}$ be its crossing indicator, then

$$\mathbb{E}[I_i] = \frac{1}{\pi/2}\int_0^{\pi/2} \frac{L\sin\theta}{d}\,d\theta = \frac{2L}{\pi d},$$

and for the total number of crossings $C=\sum_{i=1}^N I_i$ of $N$ needles, linearity gives

$$\mathbb{E}[C] = N\cdot\frac{2L}{\pi d}.$$

This is the **master formula** of the study, all later analysis builds on it.

**Remark (LOTUS, the Law of the Unconscious Statistician).** The integration over $\theta$ above is legitimate without ever deriving the law of the crossing indicator, by the **Law of the Unconscious Statistician**:
$$\mathbb E[g(\Theta)]=\int g(\theta)\,f_\Theta(\theta)\,\mathrm d\theta,$$
which lets us average over the **original** distribution and never form the distribution of $g(\Theta)$. Every derivation in this paper uses only this rule: the crossing indicator $g(\theta)=\mathbf 1\{Y\le\frac{L}{2}|\sin\theta|\}$ in this chapter, the anisotropic functional $\mu_f=\mathbb E_f|\sin\theta|$ of Section 3.9, and the spherical average $\mathbb E_{S^2}|\cos\theta|$ of Section 4.5. For contrast, deriving the law of $|\sin\Theta|$ would give the arcsine density $\frac{2}{\pi\sqrt{1-y^{2}}}$ (unbounded at $0$ and $1$), which the paper never needs, in three dimensions $|\cos\Theta|$ is exactly uniform on $[0,1]$, again a one-line consequence.

## 2.4 Barbier's Extension: Buffon's Noodle

Barbier (1860) proved that any rectifiable curve, not just a straight needle, of total length $L$, dropped at random on lines of spacing $d$, has expected number of crossings

$$\mathbb{E}[N] = \frac{2L}{\pi d},$$

regardless of shape. The proof is one line of reasoning by **linearity of expectation**: slice the curve into infinitesimal elements $ds$; each contributes expected crossings $2\,ds/(\pi d)$, and summing over all elements gives $2L/(\pi d)$, independent of shape.

**Corollary (Barbier's theorem).** The perimeter of any curve of constant width equals $\pi$ times its width. Proof idea: for a line family of fixed orientation, each grid line crossing a convex closed curve contributes exactly $2$ intersection points, and the number of crossed lines averaged over random translations is (vertical width)$/d$, hence the expected crossing count is $2w/d$ with $w$ the width in that direction. A constant-width curve has the same width in **every** direction, so its expected crossing count equals that of the circle of diameter $w$, the noodle theorem $\mathbb{E}[N]=2L/(\pi d)$ then inverts to $L=\pi w$.

---

# Chapter 3  Variance Comparison of Monte Carlo Estimators and Optimal Experimental Design

> Companion scripts: `buffon_optimal_experiment.py` (simulation and Figures 3.1/3.2), `verify_final.py` (audit of the theoretical claims), output figures: `plot_convergence.png`, `plot_variance.png`.

## 3.1  Motivation

Chapter 2 proved by linearity of expectation that any planar curve of length $L$ (straight, bent, or wiggly) dropped on lines of spacing $d$ satisfies

$$\mathbb{E}[N]=\frac{2L}{\pi d},$$

independent of shape (Buffon 1777; Laplace 1812; Barbier 1860). Two Monte Carlo estimators of $\pi$ follow immediately. The question of this chapter is: **if the goal is to estimate $\pi$ as cheaply as possible with a Buffon experiment, which method is best? How should the needle length, line spacing, and sampling scheme be chosen?**

This is a problem of **experimental design**. Our contribution is not a new theorem about $\pi$ but a systematic variance comparison of several estimators within one geometric framework, distilled into **actionable recommendations for the optimal configuration**, together with Chapter 2 (theory) and Chapter 4 (applications) it closes the loop "theory — optimization — application" of the paper.

---

## 3.2  Two Estimators from the Buffon Framework

Let $r=L/d$ be the ratio of needle length to line spacing.

### Estimator I: Classic crossing counting

Drop $N$ needles, count total crossings $C$, and set $\hat p=C/N$ to estimate the per-needle mean $p=2r/\pi$. Inverting,

$$\hat\pi_{\text{classic}}=\frac{2L\,N}{d\,C}=\frac{2r}{\hat p}.$$

For $L\le d$ ($r\le 1$) a single needle crosses at most one line, so $C\sim\mathrm{Bin}(N,p)$ with $p=2r/\pi$. For $L>d$ a single needle may cross several lines, $C$ is then a total crossing count with still $\mathbb{E}[C/N]=2r/\pi$, but no longer binomial.

### Estimator II: Angle averaging (the clean estimator)

Chapter 2 showed that, conditionally on $\theta_i$, the expected number of crossings of needle $i$ is

$$\mathbb{E}[N_i\mid\theta_i]=\frac{L|\sin\theta_i|}{d}=r|\sin\theta_i|,$$

whose average over $\theta$ is exactly $p=2r/\pi$. Using the identity

$$\pi=\frac{2}{\mathbb{E}[|\sin\theta|]},$$

we obtain an estimator that **depends on angles only**:

$$\hat\pi_{\text{clean}}=\frac{2N}{\sum_{i=1}^{N}|\sin\theta_i|}=\frac{2}{\frac{1}{N}\sum_{i=1}^{N}|\sin\theta_i|}.$$

Note that $d$ and $L$ cancel entirely from the formula: it is precisely the Monte Carlo estimator of the integral

$$\mathbb{E}[|\sin\theta|]=\frac{1}{2\pi}\int_0^{2\pi}|\sin\theta|\,d\theta=\frac{2}{\pi}.$$

---

## 3.3  Variance via the Delta Method

**Lemma 3.1.** For $\theta\sim\mathrm{U}(0,2\pi)$,
$$\mu:=\mathbb{E}|\sin\theta|=\frac{2}{\pi},\qquad \sigma^2:=\mathrm{Var}(|\sin\theta|)=\frac12-\frac{4}{\pi^2}\approx0.094715.$$

*Proof.* Direct integration, $|\sin\theta|$ is symmetric across the four quadrants. $\square$

### 3.3.1  Variance of the clean estimator

Write $\hat\pi_{\text{clean}}=2/\bar S$ with $\bar S=\frac1N\sum|\sin\theta_i|\to\mu$. The delta method gives

$$\mathrm{Var}\!\left(\frac{2}{\bar S}\right)\approx\left(\frac{2}{\mu^2}\right)^2\!\cdot\frac{\sigma^2}{N}=\frac{\pi^4}{4}\cdot\frac{\sigma^2}{N}.$$

Substituting $\sigma^2$,

$$\boxed{\mathrm{Var}(\hat\pi_{\text{clean}})\approx\frac{2.3065}{N}},\qquad \boxed{\mathrm{RMSE}(\hat\pi_{\text{clean}})\approx\frac{1.5187}{\sqrt N}}.$$

This is a result **completely independent of the geometric parameters $d,L,r$**: as long as angles are sampled uniformly at random, the variance is governed by $N$ alone.

### 3.3.2  Variance of the classic estimator ($r\le 1$)

Now $C\sim\mathrm{Bin}(N,p)$ with $p=2r/\pi$, set $\hat p=C/N$, $\hat\pi=2r/\hat p$. The delta method yields

$$\mathrm{Var}(\hat\pi)\approx\left(\frac{2r}{p^2}\right)^2\!\cdot\frac{p(1-p)}{N}=\frac{4r^2(1-p)}{p^3N}.$$

Inserting $p=2r/\pi$ and simplifying:

$$\boxed{\mathrm{Var}(\hat\pi_{\text{classic}})\approx\frac{\pi^3/(2r)-\pi^2}{N}},\qquad\boxed{\mathrm{RMSE}(\hat\pi_{\text{classic}})\approx\frac{\sqrt{\pi^3/(2r)-\pi^2}}{\sqrt N}}.$$

Typical values:

| $r=L/d$ | $\mathrm{RMSE}\times\sqrt N$ |
|---|---|
| $0.2$ | $8.22$ |
| $0.5$ | $4.60$ |
| $1.0$ | $2.37$ |

The shorter the needle, the larger the variance, $r=1$ (needle equal to the spacing) is optimal within the single-crossing regime.

### 3.3.3  Exact variance in the long-needle multi-crossing regime ($r>1$)

When $L>d$ a needle may straddle several lines and the crossing count $X$ is no longer binomial. Set $d=1$ and let $y\sim U[0,1)$ denote the **absolute** vertical coordinate of the needle center (translation invariance lets us restrict to one full cell; the rigorous statement and proof are in Lemma 3.7). For given $\theta$, write
$$u=r\sin\theta=n+\alpha,\qquad n=\lfloor u\rfloor,\ \alpha=\{u\}\in[0,1),$$
i.e. the vertical half-span $h=\tfrac12 r\sin\theta$ makes the needle cover $n$ or $n+1$ lines with probabilities $1-\alpha,\alpha$ respectively. Hence
$$\mathbb{E}[X\mid\theta]=r\sin\theta,\qquad \mathrm{Var}(X\mid\theta)=\alpha(1-\alpha).$$

**Lemma 3.2 (law of total variance).** With $\alpha(\theta)=\{r\sin\theta\}$, the exact single-needle crossing variance is
$$\mathrm{Var}(X)=\underbrace{\mathbb{E}[\alpha(1-\alpha)]}_{=:R(r)}+r^2\,\mathrm{Var}(\sin\theta),\qquad \mathrm{Var}(\sin\theta)=\tfrac12-\tfrac{4}{\pi^2}.$$
*Proof.* By the law of total variance, $\mathrm{Var}(X)=\mathbb{E}[\mathrm{Var}(X\mid\theta)]+\mathrm{Var}(\mathbb{E}[X\mid\theta])$, where the first term equals $\mathbb{E}[\alpha(1-\alpha)]=R(r)$ and the second equals $\mathrm{Var}(r\sin\theta)=r^2\mathrm{Var}(\sin\theta)$. $\square$

For $r\le1$ there is no integer crossing in $\alpha=r\sin\theta$, and the residual integrates in closed form to $R(r)=\frac{2r}{\pi}-\frac{r^2}{2}$, which substituted back gives $\mathrm{Var}(X)=p(1-p)$ with $p=2r/\pi$, consistent with Section 3.3.2, confirming the lemma in the short-needle case. For $r>1$, $R(r)$ has no elementary closed form but is computable to high precision by numerical quadrature, it converges to $\frac16$ as $r\to\infty$ (since $\{r\sin\theta\}$ becomes asymptotically uniform on $[0,1)$ and $\mathbb{E}[U(1-U)]=\frac16$), but **not monotonically**: it oscillates visibly on $r\in(1,3)$ (e.g. $R(1.5)=0.1826$ exceeds $R(2)=0.1452$) and settles toward $\frac16$ only for $r\gtrsim 5$.

Inserting the lemma into the delta method $\mathrm{Var}(\hat\pi_{\text{classic}})\approx\big(\frac{\pi^2}{2r}\big)^2\frac{\mathrm{Var}(X)}{N}$ gives
$$\boxed{\;\mathrm{Var}(\hat\pi_{\text{classic}})\approx\frac{1}{N}\Big(\frac{\pi^2}{2r}\Big)^2\Big[R(r)+r^2\big(\tfrac12-\tfrac{4}{\pi^2}\big)\Big]\;}$$

Expanding the second term: $\big(\frac{\pi^2}{2r}\big)^2 r^2\big(\frac12-\frac{4}{\pi^2}\big)=\frac{\pi^4}{4}\big(\frac12-\frac{4}{\pi^2}\big)=\frac{\pi^4}{8}-\pi^2$, which **is exactly the variance constant of the clean estimator** (Section 3.3.1). We thus obtain an **identity** that, to our knowledge, has rarely been stated explicitly at the pre-college level:
$$N\cdot\mathrm{Var}(\hat\pi_{\text{classic}})=\underbrace{\Big(\frac{\pi^2}{2r}\Big)^2 R(r)}_{>0}+\underbrace{\Big(\frac{\pi^4}{8}-\pi^2\Big)}_{=\,N\cdot\mathrm{Var}(\hat\pi_{\text{clean}})}.$$

**Theorem 3.3 (Domination).** In the sense of delta-method asymptotic variances (i.e. comparing the limits of $N\cdot\mathrm{Var}(\hat\pi)$ as $N\to\infty$; likewise throughout), for every $r>0$,
$$\mathrm{Var}(\hat\pi_{\text{classic}})\ \ge\ \mathrm{Var}(\hat\pi_{\text{clean}}),$$
with equality approached only in the limit $r\to\infty$.
*Proof.* By the identity above, the difference equals $\big(\frac{\pi^2}{2r}\big)^2 R(r)/N>0$ since $R(r)>0$. $\square$

**Remark (asymptotic meaning and a finite-$N$ technicality).** All variance formulas of this section (including Theorem 3.3) are to be read as delta-method asymptotic constants. Strictly, there is one finite-$N$ technicality: the classic estimator is undefined when $C=0$, and $\mathbb P(C=0)=(1-p)^N>0$ (for $r\le1$), so its **exact** finite-$N$ variance is infinite. But this probability is below $10^{-40}$ already for $N\ge100$ (e.g. $r=1$: $0.363^{100}\approx10^{-44}$), never encountered in any real experiment, and the simulations (Table 3.1) agree with the asymptotic theory within $1.5\sigma$. The angle-averaging estimator is unaffected ($\mathbb P(\bar S=0)=0$, a sum of continuous variables).

Numerical check (values of $N\cdot$variance constants, from the script):

| $r$ | $R(r)$ | $N\,\mathrm{Var}_{\text{classic}}$ | $N\,\mathrm{Var}_{\text{clean}}$ | difference $>0$ |
|---|---|---|---|---|
| 0.5 | 0.1933 | 21.137 | 2.307 | ✓ |
| 1.0 | 0.1366 | 5.634 | 2.307 | ✓ |
| 2.0 | 0.1452 | 3.191 | 2.307 | ✓ |
| 5.0 | 0.1530 | 2.456 | 2.307 | ✓ |
| 20.0 | 0.1598 | 2.316 | 2.307 | ✓ |

**Correction of intuition and its significance.** A natural guess is that "longer needles, which cross several lines at once, should make the classic method increasingly accurate, even better than the clean method." **The exact analysis refutes this**: the classic variance decreases overall in $r$ (with micro-oscillations of order $10^{-4}$ near $r\approx4.2,5.2,\dots$ caused by the small oscillations of $R(r)/r^2$, which affect no conclusion), but with an unbreachable floor $2.307/N$, which is precisely the clean variance. Long needles can approach the clean estimator arbitrarily closely yet never surpass it. This upgrades the conclusion of Section 3.3.1 from "the clean method ignores geometry" to "**the clean method dominates uniformly over all crossing-counting schemes**", the core original result of this chapter. In the simulations (Table 3.1, Figure 3.2), the empirical curve for $r=10$ always hugs the clean theoretical line from above, in agreement with the theorem.

---

## 3.4  Variance Reduction Techniques

Antithetic pairing, control variates, and stratification are the standard Monte Carlo variance-reduction toolbox (Hammersley & Handscomb, 1964; methodological origins in Metropolis & Ulam, 1949). This section examines each of them in the Buffon model, with the verdict "two negatives, one positive."

### 3.4.1  Antithetic sampling is useless (in fact harmful) for the clean estimator

Antithetic sampling classically pairs $u$ with $1-u$ to induce negative correlation. Pairing $\theta$ with $\theta+\pi$ here instead gives

$$|\sin(\theta+\pi)|=|-\sin\theta|=|\sin\theta|,$$

so the two "samples" of $|\sin|$ are **identical** and carry no new independent information.

**Lemma 3.4.** For the clean estimator, $N$ "antithetic samples" $(\theta_i,\theta_i+\pi)$ produce exactly the same estimate as $N/2$ independent samples, antithetic sampling therefore **halves the effective sample size**, and $\sqrt N\cdot\mathrm{RMSE}$ rises from $1.519$ to $\sqrt2\times1.519=2.148$. Far from neutral, it is **strictly harmful** for this estimator.

*Proof.* The antithetic $|\sin|$ sequence is the concatenation of two identical copies of the independent subsequence $\{|\sin\theta_j|\}_{j=1}^{N/2}$, so $\sum_{i=1}^{N}|\sin\theta_i|=2\sum_{j=1}^{N/2}|\sin\theta_j|$ and $\hat\pi=2N/(2\sum_{j=1}^{N/2}|\sin\theta_j|)=2(N/2)/\sum_{j=1}^{N/2}|\sin\theta_j|$, the clean estimate from $N/2$ samples. $\square$

Simulation verification appears in Table 3.3: $\hat\pi_{\text{anti}}(N)\equiv\hat\pi_{\text{clean}}(N/2)$ holds to machine precision.

### 3.4.2  Stratification: from Monte Carlo to numerical integration to Archimedes

If angles may be designed rather than random, take the deterministic midpoint grid ($N$ even; odd $N$ needs only special handling of the last cell and does not affect the conclusions)

$$\theta_k=\frac{2\pi}{N}\left(k+\frac12\right),\qquad k=0,1,\dots,N-1.$$

Then $\frac1N\sum_k|\sin\theta_k|$ is precisely the **midpoint rule** for the integral $\mathbb{E}|\sin\theta|=\frac{2}{\pi}$. Unlike generic integrands, the grid sum of $|\sin\theta|$ can be **evaluated in closed form**: on $[0,\pi)$ there are $N/2$ grid points with spacing $d=2\pi/N$, and the identity $\sum_{k=0}^{m-1}\sin\big(a+kd\big)=\frac{\sin^2(md/2)}{\sin(d/2)}$ (with $a=d/2$, $m=N/2$) yields

$$\sum_{\theta_k\in[0,\pi)}\sin\theta_k=\frac{\sin^2(\pi/2)}{\sin(\pi/N)}=\frac{1}{\sin(\pi/N)},$$

and the other half $[\pi,2\pi)$ contributes equally by symmetry, so $\sum_{k=0}^{N-1}|\sin\theta_k|=\frac{2}{\sin(\pi/N)}$. Substituting gives the **closed-form estimator**

$$\boxed{\;\hat\pi_{\text{strat}}=\frac{2N}{\sum_k|\sin\theta_k|}=N\sin\frac{\pi}{N}\;}$$

It has *no variance at all* (it is fully deterministic), and its Taylor expansion gives the error

$$\hat\pi_{\text{strat}}=\pi-\frac{\pi^3}{6N^2}+O(N^{-4}),$$

i.e. **monotone convergence to $\pi$ from below at rate $O(N^{-2})$**, vastly better than the Monte Carlo rate $O(N^{-1/2})$.

**Historical echo.** $N\sin(\pi/N)$ is exactly the semi-perimeter of the regular $2N$-gon inscribed in the unit circle, **Archimedes' polygonal quadrature of the circle**. In other words: *optimizing* the angle design of the Buffon experiment reproduces Archimedes' 2200-year-old method. This collapse of the "optimal random experiment" into "deterministic geometry", the random–deterministic duality, is conceptually the most elegant station of this chapter, and it closes the loop on the question that started it: the pizza-slice diameters of Section 1.1 *are* Archimedes' polygons, seen through the needle. Numerical check in Table 3.5: the simulated values agree digit-for-digit with $N\sin(\pi/N)$, and the deviation from the leading term $\pi^3/(6N^2)$ is $O(N^{-4})$.

### 3.4.3  The circularity of control variates: oracle gain versus pilot loss

The classic crossing count $X_i$ is strongly correlated with $Z_i=\sin\theta_i$, inviting the control-variate estimator $\hat p_{\text{cv}}=\bar X-\beta(\bar Z-\mu_Z)$ with $\mu_Z=\mathbb{E}[\sin\theta]=2/\pi$.

**Lemma 3.5.** $\mathrm{Cov}(X,\sin\theta)=r\,\mathrm{Var}(\sin\theta)$, so the optimal coefficient is $\beta^*=r$, and the oracle ($\mu_Z$ known) corrected variance equals exactly the residual $R(r)$:
$$\mathrm{Var}(X)-\beta^{*2}\mathrm{Var}(Z)=\big[R(r)+r^2\mathrm{Var}(\sin\theta)\big]-r^2\mathrm{Var}(\sin\theta)=R(r).$$
*Proof.* $\mathrm{Cov}(X,Z)=\mathrm{Cov}(\mathbb{E}[X\mid\theta],Z)=\mathrm{Cov}(r\sin\theta,\sin\theta)=r\,\mathrm{Var}(Z)$. $\square$

For $r=1$, $R(1)=2/\pi-1/2\approx0.1366$ against the original $\mathrm{Var}(X)=0.2313$: the **oracle control variate removes about $41\%$ of the variance**, bringing $\sqrt N\cdot\mathrm{RMSE}$ of $\hat\pi$ down from $2.37$ to $1.84$.

**But this is circular**: $\mu_Z=2/\pi$ contains the very $\pi$ being estimated. If $\mu_Z$ must be estimated from data (a pilot control variate), the conclusion reverses:

**Theorem 3.6 (Pilot loss).** Use an independent first half of the sample ($m=N/2$) to estimate $\mu_Z$ and the second half with $\beta=r$ correction, then
$$\mathrm{Var}(\hat p_{\text{pilot}})=\frac{2\,\mathrm{Var}(X)}{N}=2\,\mathrm{Var}(\hat p_{\text{classic}}),$$
i.e. the **RMSE is inflated by a factor $\sqrt2$, a pure loss**.
*Proof.* By independence of the two halves, $\mathrm{Var}(\hat p_{\text{pilot}})=\frac1m[\mathrm{Var}(X)-2r\mathrm{Cov}(X,Z)+r^2\mathrm{Var}(Z)]+\frac{r^2}{m}\mathrm{Var}(Z)$. Substituting $\mathrm{Cov}(X,Z)=r\mathrm{Var}(Z)$ turns the bracket into $\mathrm{Var}(X)-r^2\mathrm{Var}(Z)$, which added to the final term gives $\frac{\mathrm{Var}(X)}{m}=\frac{2\mathrm{Var}(X)}{N}$. $\square$

Simulation confirmation (main script, $N=5\times10^4$, $R=1000$ independent repetitions): for $r=1,2,5$ the pilot/plain RMSE ratios are $1.48,\,1.41,\,1.44$, within Monte Carlo noise of the theoretical $\sqrt2\approx1.414$.

**Methodological conclusion.** In Buffon-based estimation of $\pi$, control variates either rely on the known value $2/\pi$ (circular) or estimate it and lose. This is not a failure but a **clean negative theorem**: it funnels the entire variance-reduction design space into the single viable path of "angle averaging + stratification," reinforcing the Domination Theorem 3.3.

---

## 3.5  Numerical Experiments

Setup: $d=1$, $N\in\{100,300,10^3,3\cdot10^3,10^4,3\cdot10^4,10^5\}$, the per-$N$ sweep and Figures 3.1–3.2 use $R=300$ independent repetitions, while the summary in Table 3.1 uses $R=5000$ to suppress the noise of the RMSE estimate itself. Seeds are fixed and every number is reproducible in one run. Crossings are counted with the exact formula $X=\lfloor y+h\rfloor-\lfloor y-h\rfloor$ ($y$ the vertical coordinate of the needle center, $h=\tfrac12 r|\sin\theta|$ the half-span), exact for every $r$. All theoretical lines come from the **exact** formulas of Section 3.3 (Lemma 3.2 + delta method), no longer a Poisson approximation.

### Table 3.1  Scaled RMSE $\sqrt N\cdot\mathrm{RMSE}$: empirical ($N=10^5$, $R=5000$) vs exact theory

| Estimator | Empirical | Exact theory | Rel. deviation | $\sqrt N\cdot$bias |
|---|---|---|---|---|
| clean (angle averaging) | 1.530 ± 0.015 | 1.519 | $+0.7\%$ | $+0.02$ |
| classic $r=0.5$ | 4.529 ± 0.046 | 4.597 | $-1.5\%$ | $+0.05$ |
| classic $r=1.0$ | 2.375 ± 0.023 | 2.374 | $+0.1\%$ | $+0.04$ |
| classic $r=2.0$ | 1.783 ± 0.018 | 1.786 | $-0.2\%$ | $-0.03$ |
| classic $r=5.0$ | 1.571 ± 0.015 | 1.567 | $+0.2\%$ | $-0.02$ |
| classic $r=10.0$ | 1.542 ± 0.015 | 1.531 | $+0.7\%$ | $-0.01$ |

Every empirical RMSE agrees with the exact theory within $1.5\sigma$. Both estimator families are ratio estimators and biased at finite $N$ (the classic one is even undefined at the rare event $C=0$; see the remark after Theorem 3.3), but the systematic bias is $O(1/N)$: $\sqrt N\cdot$bias never exceeds $0.05$, far below the RMSE constants, a direct check of the delta method's validity for $N\ge10^4$. All *exact theoretical* classic values lie strictly above the clean value $1.519$ and approach it as $r$ grows, in agreement with the Domination Theorem 3.3.

### Table 3.2  Variance gap of the Domination Theorem (pure theoretical identity): $N\mathrm{Var}_{\text{classic}}-N\mathrm{Var}_{\text{clean}}=(\frac{\pi^2}{2r})^2R(r)$

| $r$ | $R(r)=\mathbb{E}[\alpha(1-\alpha)]$ | theoretical gap $(\frac{\pi^2}{2r})^2R(r)$ | $R(r)\to 1/6$ |
|---|---|---|---|
| 0.5 | 0.1933 | 18.83 |  |
| 1.0 | 0.1366 | 3.327 |  |
| 2.0 | 0.1452 | 0.884 |  |
| 5.0 | 0.1530 | 0.149 |  |
| 20.0 | 0.1598 | 0.0097 | ✓ (toward 0.1667) |

The gap is always **positive** and decays to $0$ as $r\to\infty$ (since $R(r)\to1/6$ while $(\frac{\pi^2}{2r})^2\to0$), **confirming Theorem 3.3: the classic variance strictly exceeds the clean variance, long needles only approach, never overtake**.

### Table 3.3  Antithetic uselessness (Lemma 3.4): direct demonstration of $\text{anti}\equiv\text{clean}(N/2)$

| $N$ | $\max\lvert\hat\pi_{\text{anti}}-\hat\pi_{\text{clean},N/2}\rvert$ | $\sqrt N\,\mathrm{RMSE}(\text{anti})$ | same-batch clean$(N/2)$ |
|---|---|---|---|
| 1,000 | $1.3\times10^{-15}$ | 2.129 | 2.129 |
| 10,000 | $0$ | 2.174 | 2.174 |
| 100,000 | $0$ | 2.081 | 2.081 |

The antithetic estimator coincides pointwise with the "$N/2$ independent samples" estimator (machine precision, $R=1000$ common batches), and $\sqrt N\,\mathrm{RMSE}$ sits at the $\sqrt2\times1.519=2.148$ level, Lemma 3.4 verified.

### Table 3.4  Control-variate pilot loss (Theorem 3.6): RMSE ratio should be $\sqrt2$

| $r$ | plain $\sqrt N$·RMSE | pilot $\sqrt N$·RMSE | ratio | theory $\sqrt2$ |
|---|---|---|---|---|
| 1.0 | 2.29 | 3.37 | 1.48 | 1.414 |
| 2.0 | 1.79 | 2.53 | 1.41 | 1.414 |
| 5.0 | 1.55 | 2.23 | 1.44 | 1.414 |

Ratios hug $\sqrt2$ within noise (the ratio's standard error is about $3\%$ at $R=1000$), **the pilot control variate is indeed a pure loss**.

### Table 3.5  Closed form $\hat\pi_{\text{strat}}=N\sin(\pi/N)$ and its error

| $N$ | simulated | closed form $N\sin(\pi/N)$ | error | leading term $\pi^3/6N^2$ |
|---|---|---|---|---|
| 100 | 3.14107591 | 3.14107591 | $5.167\times10^{-4}$ | $5.168\times10^{-4}$ |
| 1,000 | 3.14158749 | 3.14158749 | $5.168\times10^{-6}$ | $5.168\times10^{-6}$ |
| 10,000 | 3.14159260 | 3.14159260 | $5.168\times10^{-8}$ | $5.168\times10^{-8}$ |
| 100,000 | 3.14159265 | 3.14159265 | $5.168\times10^{-10}$ | $5.168\times10^{-10}$ |

Simulation and closed form **agree digit-for-digit** (the estimator is deterministic), errors match the leading term $\pi^3/6N^2$ to four decimal places, and each factor-10 increase in $N$ shrinks the error by a factor of 100, confirming $O(N^{-2})$.

### Figure 3.1  Convergence trajectories / Figure 3.2  Log-log RMSE comparison

![Fig. 1 Convergence trajectories](plot_convergence.png)

![Fig. 2 RMSE comparison](plot_variance.png)

Figure 3.2: solid lines are empirical Monte Carlo RMSE, dashed lines of the same color are **exact theoretical** values $\sqrt{N\,\mathrm{Var}}$, the purple dotted line is the stratified error with its visibly steeper slope ($O(N^{-2})$). **For every $r$, the exact theoretical dashed classic line lies above the clean theoretical line**, a direct picture of the Domination Theorem 3.3.

---

## 3.6  Optimal Experimental Design: Conclusions

Combining theory and simulation, four directly actionable recommendations, stratified by "can the angles be designed?":

1. **Random throws only (a real physical experiment)**: whatever the needle length $r$, **use the angle-averaged clean estimator** $\hat\pi=2N/\sum|\sin\theta_i|$. By the Domination Theorem 3.3 its variance is **uniformly optimal among all crossing-counting schemes** ($\sqrt N\cdot\mathrm{RMSE}=1.519$). Moreover $d$ and $L$ cancel from the formula entirely, the estimator is **immune to measurement errors of the needle length and line spacing** (the classic estimator passes such relative errors straight into $\hat\pi$, creating a natural accuracy floor of order $1\%$), and no "did it cross?" judgment is needed, the price is recording each needle's angle (a photo-protractor suffices), and the assumptions are fewer (uniform angles only, whereas classic counting needs uniform position *and* uniform angles). "Longer needles are better" is an illusion, long needles only press the classic variance down toward $1.519$, never below it.

2. **Hoping to add control variates to classic counting**: Theorem 3.6 shows that whenever $\mu_Z=2/\pi$ must be estimated from the data (the honest case), the pilot control variate loses a factor $\sqrt2$. **Abandon this route.**

3. **Designable angles (rotating stage / computer)**: use the **stratified midpoint grid** directly, giving the closed form $\hat\pi_{\text{strat}}=N\sin(\pi/N)$ with error $-\pi^3/(6N^2)$ and convergence rate $O(N^{-2})$, the most efficient of all schemes, and literally Archimedes' polygonal method.

4. **For extreme accuracy with deterministic computation**: Richardson extrapolation $\hat\pi_R=\frac{4\hat\pi_{2N}-\hat\pi_N}{3}$ on $N\sin(\pi/N)$ (killing the $N^{-2}$ leading error) accelerates to $O(N^{-4})$. Measured: at $N=100$ the error drops from $5.17\times10^{-4}$ to $6.4\times10^{-9}$ (about five orders of magnitude), at $N=10^4$ it reaches the double-precision machine limit. Stated as an outlook.

5. **Use the orthogonal grid whenever possible**: adding one perpendicular family (cost: drawing lines, not throwing needles) drops the counting floor from $2.307/N$ to $0.0943/N$ (variance 24.5×, RMSE 5×), grid counting remains dominated by its own clean version (Theorem 3.13). When angles are designable, use the offsets $\delta_\pm=(1\pm1/\sqrt3)/2$ instead of the midpoint (Proposition 3.15), $O(N^{-4})$ for free.

In one sentence: **the answer to the "optimal Buffon experiment" is highly concentrated, random throws, use angle averaging, designable angles, use the stratified grid (= Archimedes), control variates are useless in this model.**

---

## 3.7  Exact Distribution of the Crossing Count and Estimator Optimality

Section 3.3 carried the crossing count up to second moments, but that is only partial information about the distribution. This section gives the **complete distributional characterization**, and from it derives two results not (to our knowledge) systematically studied at the high-school level: the crossing count undergoes an "under-dispersion → over-dispersion" phase transition, and the angle-averaging estimator sits exactly on the information-theoretic lower bound.

**Lemma 3.7 (conditional two-point law).** Fix the angle $\theta$ between needle and the lines, and set $a=r\sin\theta$, $m=\lfloor a\rfloor$, $f=\{a\}=a-m$ (the fractional part). Then the crossing count satisfies

$$X\mid\theta \;=\, m+\mathrm{Bernoulli}(f),$$

that is, $\mathbb P(X=m\mid\theta)=1-f$ and $\mathbb P(X=m+1\mid\theta)=f$.

**Proof.** The absolute coordinate $x_0$ of the needle center, perpendicular to the lines, is uniform on $[0,d)$. In units of $d$ the half-span is $a/2$, so $X=\lfloor x_0+\tfrac a2\rfloor-\lceil x_0-\tfrac a2\rceil+1$. The interval $[x_0-\tfrac a2,\ x_0+\tfrac a2]$ has length exactly $a$, as $x_0$ sweeps $[0,d)$, the number of integer lattice lines crossed takes only the two adjacent integers $m$ and $m+1$, with the probability of $m+1$ equal to the fractional part $f$. $\blacksquare$

**Corollary 3.8 (closed-form PMF).** With $\theta\sim U(0,\pi/2)$ (density $\tfrac2\pi$),

$$P(X=k)=\frac{2}{\pi}\int_0^{\pi/2}\Big[\mathbf1\{m=k\}(1-f)+\mathbf1\{m=k-1\}\,f\Big]\,d\theta.$$

**Theorem 3.9 (over-dispersion phase transition).** The crossing-count variance decomposes exactly as

$$\mathrm{Var}(X)=\mathbb E\big[f(1-f)\big]+\mathrm{Var}(a),$$

all expectations taken over $\theta\sim U(0,\pi/2)$. There is a **unique threshold** $r_*\approx 6.440$: for $r<r_*$, $\mathrm{Var}(X)<\mathbb E[X]$ (under-dispersion), while for $r>r_*$, $\mathrm{Var}(X)>\mathbb E[X]$ (over-dispersion), and

$$\frac{\mathrm{Var}(X)}{\mathbb E[X]}\;\xrightarrow{\;r\to\infty\;}\;\frac{\pi}{2}\Big(\frac12-\frac{4}{\pi^2}\Big)\,r\;\approx\;0.14878\,r\;\to\;\infty.$$

The dominant term comes from $\mathrm{Var}(a)=r^2\,\mathrm{Var}(\sin\theta)=r^2(\tfrac12-\tfrac{4}{\pi^2})$, while $\mathbb E[f(1-f)]\to\tfrac16$ is only a constant.

On uniqueness: for $r\le1$ the binomial identity gives analytically $\mathrm{Var}(X)/\mathbb E[X]=1-p=1-\tfrac{2r}{\pi}<1$, so short needles are always under-dispersed, for $r>1$, a high-precision numerical sweep of the dispersion $D(r)=\mathrm{Var}(X)/\mathbb E[X]$ over $r\in[10^{-2},10^{4}]$ (script `verify_final.py`, 6001 points) shows $D(r)-1$ changes sign exactly once, and bisection refines $r_*=6.4403$.

**Corollary 3.10.** The classical Poisson approximation (requiring $\mathrm{Var}=\mathbb E[X]$) is exact **only at the single point** $r=r_*$, for $r>r_*$ the true distribution is strongly over-dispersed and the Poisson approximation systematically underestimates the variance, which explains, from the distributional side, the exact variance formula of Section 3.3.3 and transcends it. Numerics ($3\times10^6$ samples, script `verify_final.py`) confirm: at $r=5$, $\mathrm{Var}(X)=2.521<\mathbb E[X]=3.183$ (under-dispersed), at $r=10$, $\mathrm{Var}(X)=9.629>\mathbb E[X]=6.366$ (over-dispersed), the total-variation distance between the closed-form PMF (Corollary 3.8) and the empirical frequencies is $2.2\times10^{-4}$ and $5.7\times10^{-4}$ respectively.

![Figure 3.4 Dispersion ratio and the unique phase transition](plot_phase.png)

Figure 3.4: the exact dispersion ratio $\mathrm{Var}(X)/\mathbb E[X]$ from Lemma 3.7 crosses $1$ exactly once, at $r_*\approx6.44$ (script `make_paper_figures.py`, closed-form curves). Below $r_*$ the crossing count is under-dispersed and the Poisson approximation overstates the variance, above $r_*$ it is over-dispersed and Poisson understates it, so the approximation is valid at a single point only. The small oscillations near $r\approx2$ come from the fractional part in $R(r)$ and do not affect the crossing.

**Theorem 3.11 (efficient estimation and the information bound).** Let $Z=|\sin\theta|$ and $\mu=\mathbb E Z=\tfrac2\pi$. Consider the robust class of estimators $T=T(Z_1,\dots,Z_N)$ that remain unbiased under *every* perturbation of the angle distribution, i.e. $\mathbb E_F[T]=\mathbb E_F[Z]$ for all distributions $F$. Within this class the sample mean $\bar Z=\tfrac1N\sum_i Z_i$ is the **unique uniformly minimum-variance unbiased estimator**, with variance

$$\mathrm{Var}(\bar Z)=\frac{\mathrm{Var}(Z)}{N}=\frac{\tfrac12-\tfrac{4}{\pi^2}}{N}\approx\frac{0.094715}{N},$$

which simultaneously attains the Cramér–Rao lower bound (embedding $F$ in a location submodel gives Fisher information $I(\mu)=1/\mathrm{Var}(Z)$).

*Proof.* Rao–Blackwell first: let $T_{\mathrm{RB}}=\mathbb E[T\mid\text{sample multiset}]$ (the order statistics), so $\mathrm{Var}(T)\ge\mathrm{Var}(T_{\mathrm{RB}})$, it suffices to show $T_{\mathrm{RB}}=\bar Z$. Take any $F$ supported on a finite set $\{z_1,\dots,z_m\}$ with weights $p_1,\dots,p_m$. Grouping samples by the count vector $c=(c_1,\dots,c_m)$ ($\sum_i c_i=N$), unbiasedness $\mathbb E_F[T]=\sum_i p_iz_i$ becomes

$$\sum_{c}\,W(c)\,\prod_i p_i^{\,c_i}=\sum_i p_iz_i\qquad\text{for all }(p_1,\dots,p_m)\text{ in the simplex},$$

where $W(c)=\mathbb E[T\mid\text{multiset }c]$. The monomials $\prod_i p_i^{c_i}$ are linearly independent on the simplex, so comparing coefficients: for every count vector $c$, $W(c)$ equals the arithmetic mean of that multiset, i.e. $T_{\mathrm{RB}}=\bar Z$. $\blacksquare$

**Remark.** If one were allowed to *assume* the angle distribution uniform, the constant $2/\pi$ would be a zero-variance "estimator", but that is precisely assuming the $\pi$ we want to estimate, a circularity that the robust-unbiasedness requirement exactly rules out. Hence by the delta method, the variance constant $2.307/N$ of $\hat\pi_{\mathrm{clean}}=2/\bar Z$ is the **best possible** within the class "estimate $\pi$ from angle samples", the Domination Theorem 3.3 asserts *relative* optimality, this theorem strengthens it to *absolute* optimality. Numerics ($N=10^5$, $3000$ replications) give $N\cdot\mathrm{Var}(\bar Z)=0.0971$, consistent with the theory value $0.0947$ within the Monte Carlo error ($\pm2.6\%$).

---

## 3.8  Orthogonal Grid and Design Principle: the Buffon–Laplace Complete Solution and the Offset-Family Closed Form

The preceding sections all work on "one family of parallel lines." This section delivers on two promises: extending the whole analysis to the **orthogonal grid** (the Buffon–Laplace case, previously deferred in 5.2), and answering a design question, **when angles can be designed, is the midpoint grid (Archimedes) the optimal design?** The answer is no, and both results come with closed forms.

**Grid model.** Overlay two perpendicular line families of spacing $d$. Take $d=1$, the needle center's two coordinates $(y_v,y_h)$ are independent uniform on $[0,1)^2$, crossing of the vertical family depends only on $y_v$ and of the horizontal family only on $y_h$, so **the two crossing counts are conditionally independent given $\theta$.** Write $s=|\sin\theta|$, $c=|\cos\theta|$, $r=L/d$.

**Lemma 3.12 (grid two-point law).** Given $\theta$, the per-family counts satisfy the two-point law of Lemma 3.7:
$$X_v = m_v+\mathrm{Bernoulli}(\{rs\}),\qquad X_h = m_h+\mathrm{Bernoulli}(\{rc\}),$$
and are conditionally independent. Hence $\mathbb E[X]=4r/\pi$ and
$$\mathrm{Var}(X)=2R(r)+r^2\,\mathrm{Var}(s+c),\qquad \mathrm{Var}(s+c)=1+\frac{2}{\pi}-\frac{16}{\pi^{2}}.$$
*Proof.* Identical line by line to Lemmas 3.7 and 3.2 (independent coordinates → the two $R(r)$ terms add; $\mathrm{Var}$ of the sum carries $r^2$). For the constant: $(s+c)^2=1+|\sin 2\theta|$, $\mathbb E|\sin 2\theta|=2/\pi$, $\mathbb E(s+c)=4/\pi$, so $\mathrm{Var}(s+c)=1+2/\pi-16/\pi^2\approx0.01548$. $\blacksquare$

**Theorem 3.13 (grid identity and double domination).** With the counting estimator $\hat\pi_{\text{grid}}=4r/\bar X$ and the grid-clean estimator $\hat\pi_{\text{grid}}^{\dagger}=4/\overline{(s+c)}$, the delta-method asymptotic constants satisfy
$$N\,\mathrm{Var}(\hat\pi_{\text{grid}})\;=\;\underbrace{\Big(\frac{\pi^{2}}{4r}\Big)^{2}\!\cdot 2R(r)}_{>0}\;+\;\underbrace{\frac{\pi^{4}}{16}\Big(1+\frac{2}{\pi}-\frac{16}{\pi^{2}}\Big)}_{=\,N\mathrm{Var}(\hat\pi_{\text{grid}}^{\dagger})\,=\,0.0943}.$$

**Corollary 3.14 (a 24.5-fold floor, consistent with Theorem 3.11).** The grid pushes the counting method's floor from $2.3065/N$ down to $0.0943/N$: **a factor 24.5 in variance, ≈ 4.95 in RMSE.** No contradiction with Theorem 3.11: 3.11 is confined to the class observing *angles only*, whereas grid counting leaks extra information, "which family was hit" carries joint information about $\theta$ and the position $(y_v,y_h)$, and the statistic $s+c\in[1,\sqrt2]$ fluctuates an order of magnitude less than $|s|$. Structurally the picture is exactly parallel to Theorem 3.3: **the grid counting estimator is still dominated by the angle estimator inside it, approaching but never overtaking.** Numerical comparison (asymptotic constants and $N=10^5$, $R=1000$ simulation; script `grid_and_design.py`, seed 20260915):

### Table 3.6  Grid vs single line: asymptotic constants and simulation

| $r$ | $N\mathrm{Var}_{\text{grid}}$ | $\sqrt{N\mathrm{Var}}$ theory | simulation $\sqrt N$·RMSE | $N\mathrm{Var}_{\text{line}}$ | grid/line |
|---|---|---|---|---|---|
| 1.0 | 1.758 | 1.326 | 1.313 (−1.0%) | 5.634 | 0.31 |
| 2.0 | 0.536 | 0.732 | 0.725 (−1.1%) | 3.191 | 0.17 |
| 5.0 | 0.169 | 0.411 | 0.401 (−2.4%) | 2.456 | 0.07 |
| 10.0 | 0.113 | 0.337 | — | 2.345 | 0.05 |
| $r\to\infty$ | 0.0943 | 0.307 | 0.303 (clean) | 2.3065 | — |

(The grid strictly beats single-line counting and the single-line clean estimator at every tested $r$; the monotone comparison for general $r$ is numerically verified, not claimed as a theorem.)

**Proposition 3.15 (offset-family closed form; the midpoint is not optimal).** For the designable grid $\theta_k=2\pi(k+\delta)/N$ ($N$ even, $0\le\delta<1$) the grid sum of $|\sin\theta|$ has the **closed form**
$$\hat\pi(\delta)=\frac{N\sin(\pi/N)}{\cos\big(\pi(2\delta-1)/N\big)},\qquad
\hat\pi(\delta)-\pi=\frac{\pi^{3}}{N^{2}}\Big(\frac{(2\delta-1)^{2}}{2}-\frac{1}{6}\Big)+O(N^{-4}).$$
*Proof.* On $[0,\pi)$ the arithmetic-angle sine-sum identity (same as §3.4.2) gives $\sum|\sin\theta_k|=\tfrac{2}{\sin(\pi/N)}\cos\!\big(\tfrac{\pi(2\delta-1)}{N}\big)$; invert and Taylor-expand. $\blacksquare$

Consequently: (i) the two special offsets $\delta_\pm=\frac12(1\pm1/\sqrt3)$ **annihilate the $N^{-2}$ leading term exactly**, with $\hat\pi(\delta_\pm)-\pi=+\dfrac{\pi^{5}}{270\,N^{4}}+O(N^{-6})$; in particular, the midpoint grid $\delta=1/2$ is not design-optimal. (ii) Endpoint alignment $\delta=0$ doubles the midpoint's error with reversed sign ($+\pi^3/3N^2$). Numerical check (closed form equals the grid sum to $10^{-12}$):

### Table 3.7  Offset-family errors: $\delta_\pm$ reach $O(N^{-4})$

| $N$ | $\delta=0$ | $\delta=1/2$ | $\delta_\pm$ | theory $\pi^3/3N^2$ | $\pi^3/6N^2$ | $\pi^5/270N^4$ |
|---|---|---|---|---|---|---|
| 100 | $1.034\times10^{-3}$ | $5.167\times10^{-4}$ | $1.134\times10^{-8}$ | $1.034\times10^{-3}$ | $5.168\times10^{-4}$ | $1.133\times10^{-8}$ |
| 1,000 | $1.034\times10^{-5}$ | $5.168\times10^{-6}$ | $1.133\times10^{-12}$ | $1.034\times10^{-5}$ | $5.168\times10^{-6}$ | $1.133\times10^{-12}$ |
| 10,000 | $1.034\times10^{-7}$ | $5.168\times10^{-8}$ | $4.4\times10^{-16}{}^{*}$ | $1.034\times10^{-7}$ | $5.168\times10^{-8}$ | $1.133\times10^{-16}$ |

($^*$ the true value is below double precision; the displayed value is the machine limit. Each $\times10$ in $N$ shrinks the $\delta_\pm$ error by $10^4$, confirming $O(N^{-4})$.)

**Remark.** The optimal offset $\pm1/\sqrt3$ is exactly the normalized node location of the two-point Gauss–Legendre rule on an interval; here the cancellation is an elementary fact about periodic grid sums. We claim only what is proved within the class of uniform offset grids, the closed form, the annihilation of the leading error, and the $O(N^{-4})$ rate, and make no stronger assertions beyond it. Combined with 3.4.2: **the limit of the "optimal random experiment" is not a single constant (Archimedes' midpoint) but a family of designs, the truly optimal Buffon design uses the offsets $\delta_\pm$.**

**Proposition 3.16 (complete characterization within the design class, uniqueness and sign).** Let $e_N(\delta)=\hat\pi(\delta)-\pi$ with leading coefficient $c(\delta)=\pi^{3}\big[(2\delta-1)^{2}/2-1/6\big]$. For $0\le\delta<1$:

1. **Unique optimality:** $c(\delta)=0\iff|2\delta-1|=1/\sqrt3\iff\delta=\delta_\pm$, as $c$ is linear in $(2\delta-1)^2$ it has exactly these two roots, **$\delta_\pm$ are the unique designs in the uniform-offset class attaining $o(N^{-2})$ (in fact $O(N^{-4})$)**;
2. **Sign partition:** $c(\delta)<0$ (convergence from below) iff $\delta\in(\delta_-,\delta_+)$, and $c(\delta)>0$ (from above) otherwise;
3. **Role of the midpoint:** $\delta=1/2$ sits at the center of the "from-below" interval and maximizes $|c|$ there ($|c|=\pi^{3}/6$, against $0$ at the endpoints), the midpoint is therefore the most *conservative* (never overshoots) design, not the *fastest*.

*Proof.* (1) and (2) follow from linearity of $c$ in $(2\delta-1)^2$, (3) by substituting $\delta=1/2$. $\blacksquare$

In short: **Archimedes' midpoint wins on "safety" (no overshoot), the Gauss offsets $\delta_\pm$ win on "speed" ($O(N^{-4})$), the two split the offset axis into three regimes.**

![Figure 3.3 Results at a glance: variance ladder and design-family convergence spectrum](plot_ladder.png)

Figure 3.3: left, the "variance ladder", asymptotic $\sqrt N\cdot\mathrm{RMSE}$ constants of all schemes (from domination to the grid: $8.22\to4.60\to2.37$ classic-line, $1.519$ clean-line, $0.307$ grid floor; Theorem 3.3, Corollary 3.14). right, the "design-family spectrum", offsets $\delta$ moving from $O(N^{-2})$ (including Archimedes' midpoint) to $O(N^{-4})$ at $\delta_\pm$ (Propositions 3.15–3.16), against the $O(N^{-1/2})$ floor of random throwing. Together they answer this paper's question: **how accurate can a needle experiment possibly be?**

![Figure 3.5 Archimedean midpoint versus Gauss offsets](plot_offset.png)

Figure 3.5: closed-form error $|\hat\pi-\pi|$ of the offset family against the number of angular strata $N$ (script `make_paper_figures.py`). The Archimedean midpoint $\delta=1/2$ follows $\pi^3/(6N^2)$, while the Gauss offsets $\delta_\pm=(1\pm1/\sqrt3)/2$ annihilate the leading term and drop as $O(N^{-4})$, gaining three orders of magnitude by $N\approx128$. The midpoint is therefore the natural design but not the optimal one.

---

## 3.9  Anisotropic Throwing: Systematic Bias, Non-Identifiability, and a Corrected Estimator

Sections 3.1–3.8 rest on one implicit assumption: the needle's orientation $\theta$ is **uniform** on $[0,2\pi)$. Real throwing almost never satisfies it, a hand throw carries kinetic habit (the needle keeps leaving at some comfortable angle), and when the "needle" is a fiber in a material slice, its orientation distribution is anisotropic by nature. This section answers three questions in sequence: **how large is the bias? which biases are even *visible*? can it be corrected?** (Numerical verification: `anisotropy_bias.py`, `anisotropy_grid.py`, seed 20261009.)

**Setup.** Let the needle orientation have density $f$ (with the line family as reference axis), $f>0$, $\int_0^{2\pi}f=1$. Write $\mu_f=\mathbb E_f|\sin\theta|$. The uniform case gives $\mu_u=2/\pi$, and both $\pi$ estimators, the classic counting estimator $\hat\pi=2r/\bar I$ and the clean angle estimator $\hat\pi^\dagger=2/\overline{|\sin\theta|}$, used, in the derivations of 3.1–3.2, nothing more than $\mathbb E[I]=r\,\mu_f$ and $\mathbb E|\sin\theta|=\mu_f$. Hence:

**Theorem 3.17 (Common anisotropic bias).** If $\theta\sim f$, both the classic counting and the angle-averaging estimators converge in probability to the same limit
$$\hat\pi\;\xrightarrow{p}\;\frac{2}{\mu_f},\qquad \frac{\hat\pi-\pi}{\pi}\;\to\;\frac{\mu_u}{\mu_f}-1 .$$
Both estimators are biased **at once**, by exactly the same amount, the angle information offers no shelter. *Proof.* The strong law gives $\bar I\to r\mu_f$ and $\overline{|\sin\theta|}\to\mu_f$, divide by the truth $\pi=2/\mu_u$. $\blacksquare$

**Fourier characterization.** $|\sin\theta|$ is even and $\pi$-periodic, expanding it and taking expectations termwise (justified by uniform convergence) gives

**Lemma 3.18 (Harmonic characterization of the bias).** With $\mu_{2m}=\mathbb E_f[\cos 2m\theta]$,
$$\mu_f=\frac2\pi-\frac4\pi\sum_{m\ge1}\frac{\mu_{2m}}{4m^2-1},$$
so the relative bias equals $\dfrac{2}{\pi\mu_f}-1=2\displaystyle\sum_{m\ge1}\frac{\mu_{2m}}{4m^2-1}+O(\|\mu_{2m}\|^2)$: **only even cosine harmonics contribute, with weights decaying like $1/(4m^2-1)$**, a $\cos2\theta$ preference distorts the estimate five times as strongly as a $\cos4\theta$ one.

![Figure 3.6 Anisotropic bias from even harmonics](plot_aniso.png)

Figure 3.6: the relative bias of $\hat\pi$ as a function of $c=\mu_2=\mathbb E_f[\cos2\theta]$ (that is, $f\propto1+2c\cos2\theta$), from the closed form of Lemma 3.18 (script `make_paper_figures.py`). A $10\%$ first cosine moment already shifts the estimate by about $7\%$, and the second-harmonic correction changes the slope only slightly, confirming the $1/(4m^2-1)$ decay of the weights. The bias is odd in $c$: favouring angles near the lines and favouring perpendicular angles distort in opposite directions.

**Theorem 3.19 (Non-identifiability).** From the crossing data (indeed, from any joint distribution of crossings and angles) **only the even cosine part** $\{\mu_{2m}\}_{m\ge1}$ **of $f$ can be recovered**: two orientation densities with identical even cosine coefficients induce identical crossing distributions. In particular, odd harmonics and all sine terms are **in principle invisible**.
*Proof.* $\mu_f$ depends on $f$ only through $\mu_{2m}=\int f\cos 2m\theta$ (take expectations in the expansion above), if $f_1-f_2$ is orthogonal to every $\cos 2m\theta$, the two experiments are indistinguishable. $\blacksquare$

This is the good news hidden in the bad: **the sources of bias are compressed into an enumerable list of coefficients**, and those are directly estimable from the recorded angles ($\hat\mu_{2m}=\overline{\cos2m\theta}$). Correction therefore works:

**Theorem 3.20 (Corrected estimator).** Let $\hat\mu_{2m}=\overline{\cos 2m\theta}$ (sample means over the recorded needle angles) and define
$$\hat\pi_{\rm corr}=\frac{2}{\ \overline{|\sin\theta|}+\dfrac{4}{3\pi}\,\hat\mu_{2}+\dfrac{4}{15\pi}\,\hat\mu_{4}\ } .$$
If the even harmonics of $f$ vanish for $m>M$, the estimator truncated at $m\le M$ is **consistent**, in general the residual bias is of higher order in $-\tfrac4\pi\sum_{m>M}\mu_{2m}/(4m^2-1)$. *Proof.* The denominator is the truncated sample version of $\mu_f=\tfrac2\pi-\tfrac4\pi\sum_{m\ge1}\mu_{2m}/(4m^2-1)$ and converges in probability to it, when the even harmonics stop at $m\le M$ it equals $\mu_f$, and continuity gives consistency. $\blacksquare$

### Table 3.8  Anisotropic throwing: $\mu_f$ and the shared systematic bias of both estimators

| $f(\theta)-\tfrac{1}{2\pi}$ | $\mu_f$ (theory) | Relative bias (theory) | Relative bias (simulation) |
|---|---|---|---|
| uniform | 0.636620 | — | $+0.07\%$ |
| $+0.02\cos\theta$ (odd) | 0.636620 | 0 (invisible) | $+0.04\%$ |
| $+0.02\cos3\theta$ (odd) | 0.636620 | 0 (invisible) | $+0.09\%$ |
| $+0.02\cos2\theta$ | 0.609953 | $\bm{+4.37\%}$ | $+4.38\%$ |
| $-0.02\cos2\theta$ | 0.663286 | $-4.02\%$ | $-4.02\%$ |
| $+0.02\cos4\theta$ | 0.631286 | $+0.85\%$ | $+0.86\%$ |
| $+0.04\cos2\theta$ | 0.583286 | $\bm{+9.14\%}$ | $+9.16\%$ |
| $+0.02\cos2\theta+0.015\cos4\theta$ | 0.605953 | $+5.06\%$ | $+5.18\%$ |

(Classic counting and the clean angle-based estimator yield **the same** bias column, Theorem 3.17. The odd-harmonic cases sit within Monte Carlo noise: non-identifiability is not approximate, it is exact.)

### Table 3.9  Corrected estimator: $\hat\pi_{\rm corr}=\dfrac{2}{\ \overline{|\sin\theta|}+\tfrac{4}{3\pi}\overline{\cos2\theta}+\tfrac{4}{15\pi}\overline{\cos4\theta}\ }$

| $f(\theta)-\tfrac{1}{2\pi}$ | Raw bias | Corrected ($\cos2\theta$ only) | Corrected (incl. $\cos4\theta$) |
|---|---|---|---|
| uniform | $+0.07\%$ | $-0.001\%$ | $-0.003\%$ |
| $+0.02\cos\theta$ (odd) | $+0.04\%$ | $+0.02\%$ | $+0.003\%$ |
| $+0.02\cos3\theta$ (odd) | $+0.09\%$ | $-0.010\%$ | $-0.002\%$ |
| $+0.02\cos2\theta$ | $+4.38\%$ | $+0.010\%$ | $+0.002\%$ |
| $-0.02\cos2\theta$ | $-4.02\%$ | $-0.005\%$ | $-0.003\%$ |
| $+0.04\cos2\theta$ | $+9.16\%$ | $-0.020\%$ | $+0.007\%$ |
| $+0.02\cos2\theta+0.015\cos4\theta$ | $+5.18\%$ | $+0.64\%$ | $\bm{+0.003\%}$ |

(Correcting only the $\cos2\theta$ term leaves a 0.87% residue for $\cos4\theta$-type throwing, the $m$-th term decays like $1/(4m^2-1)$ but does not vanish; adding the $\cos4\theta$ term returns every tested distribution to the $10^{-2}\%$ level. For pure $\cos2\theta$ perturbations the correction cancels the bias **exactly in expectation**. The price: every needle's angle must be recorded, surrendering the clean estimator's angle-free convenience.)

**Proposition 3.21 (The orthogonal grid is immune to first-order anisotropy).** In the grid setting of Section 3.8 with $\theta\sim f$,
$$\mu_{\sin}+\mu_{\cos}=\frac4\pi-\frac8\pi\sum_{j\ge1}\frac{\mu_{4j}}{16j^2-1},\qquad \hat\pi_{\rm grid}=\frac{4}{\overline{|\sin\theta|}+\overline{|\cos\theta|}} .$$
In particular the first-order anisotropy $\mu_2$ cancels **exactly in expectation**, the sensitivity to $\mu_4$ doubles (weight $8/15\pi$), but the $1/15$ harmonic weight keeps its practical impact small (a $0.02$ $\cos4\theta$ perturbation still costs only $+1.0\%$).
*Proof.* $\mathbb E_f|\cos\theta|=\mathbb E_f|\sin(\theta+\pi/2)|$, applying the same expansion to the shifted density, whose even coefficients are $(-1)^m\mu_{2m}$, terms with odd $m$ carry coefficient $1+(-1)^m=0$ while $m=2j$ terms double. $\blacksquare$

Monte Carlo ($N=6\times10^5$): under $\cos2\theta$-type throwing the single line biases at $+4.38\%/-4.02\%/+9.16\%$ ($c=+0.02,-0.02,+0.04$), while the grid gives $+0.17\%/-0.004\%/+0.05\%$. **The grid's superiority thereby gains a second, structural meaning: it wins not only in variance (Corollary 3.14) but is also structurally immune to the commonest throwing anisotropy.**

**Remark (a historical echo).** Lazzarini's "suspiciously precise" $\hat\pi=3.1415929$ (1901) is usually attributed to optional stopping or data selection (Gridgeman, 1960; Badger, 1994). Theorem 3.17 quantifies an alternative mechanism: for $f(\theta)=(1+a_2\cos2\theta)/(2\pi)$ the relative bias is $\approx a_2/3$, so reproducing a six-decimal agreement with $\pi$ would require $|a_2|\approx2.4\times10^{-7}$. Such a minute directional bias is far less plausible than optional stopping, and we record it only as a quantitative bound on any directional explanation.

In one sentence: **uniformity is not free, but its price can be computed exactly (Theorem 3.17), and most of it can be redeemed (Theorem 3.20 and Proposition 3.21).**

### 3.9.1  Locked Orientation: Dart Throwing and Its Unique Unbiased Angle

Table 3.8 perturbs the uniform law by a few small harmonics. The opposite extreme is a **locked orientation**, $f=\delta_\alpha$: the needle keeps a fixed angle $\alpha$ to the line family. This is the "dart throwing" experiment, with the needle's axis pointing along the thrower's line of sight, and it is the two-dimensional counterpart of a fixed-direction stereological probe (Section 4.3).

**Proposition 3.22 (locked-orientation estimate and its unique unbiased angle).** If $\theta\equiv\alpha$ is deterministic, then $\mu_f=|\sin\alpha|$ and both estimators satisfy
$$\hat\pi\;\xrightarrow{p}\;\frac{2}{|\sin\alpha|},$$
independently of the needle ratio $r=L/d$. The relative bias is $\dfrac{2}{\pi|\sin\alpha|}-1$, and on $(0,\pi/2)$ there is exactly one unbiased angle,
$$\alpha^*=\arcsin\frac2\pi\approx39.5402^\circ .$$
*Proof.* $\mu_{\delta_\alpha}=|\sin\alpha|$, substitute into Theorem 3.17. Unbiasedness requires $|\sin\alpha|=\mu_u=2/\pi$, which has the single solution $\alpha^*$ on $(0,\pi/2)$. The limit is free of $r$ because the crossing probability $r|\sin\alpha|$ and the factor $r$ in the estimator cancel. $\blacksquare$

### Table 3.10  Locked orientation: $\hat\pi=2/|\sin\alpha|$ and its bias ($N=2\times10^6$, script `fixed_orientation.py`, seed 20261213)

| $\alpha$ | $\lvert\sin\alpha\rvert$ | $\hat\pi$ (theory) | $\hat\pi$ (MC) | rel. bias (theory) |
|---|---|---|---|---|
| $5^\circ$ | 0.087156 | 22.9474 | 22.9976 | $+632.0\%$ |
| $10^\circ$ | 0.173648 | 11.5175 | 11.5314 | $+267.1\%$ |
| $20^\circ$ | 0.342020 | 5.8476 | 5.8465 | $+86.1\%$ |
| $30^\circ$ | 0.500000 | 4.0000 | 4.0001 | $+27.3\%$ |
| $\alpha^*=39.5402^\circ$ | 0.636620 | 3.14159 | 3.14313 | $0$ |
| $45^\circ$ | 0.707107 | 2.8284 | 2.8298 | $-9.9\%$ |
| $60^\circ$ | 0.866025 | 2.3094 | 2.3095 | $-26.5\%$ |
| $90^\circ$ | 1.000000 | 2.0000 | 1.9992 | $-36.3\%$ |

The most intuitive throwing direction is the worst one: with the needle held perpendicular to the lines ($\alpha=90^\circ$, maximum crossings) the estimate is exactly $2$, a $36\%$ underestimate. The unbiased angle $\alpha^*\approx39.54^\circ$ is not a design choice but a compensation point where a single locked direction reproduces the average $|\sin\theta|$ of a uniform throw. It is a second "special value" of the same kind as the Gauss offsets $\delta_\pm$ of Section 3.8.

![Figure 3.7 Locked-orientation estimator and its unique unbiased angle](plot_dart.png)

Figure 3.7: the locked-orientation estimator $\hat\pi=2/|\sin\alpha|$ on a log scale (script `make_paper_figures.py`). It crosses the true $\pi$ exactly once at $\alpha^*=\arcsin(2/\pi)\approx39.54^\circ$, where the slant amplification $m=1/\sin\alpha^*$ equals the Barbier constant $\pi/2$ of Section 4. Perpendicular throwing gives $\hat\pi=2$ and near-parallel throwing makes the estimate diverge, so the most intuitive angle is the worst one.

**Remark (what aiming changes, and what it does not).** Rotating the observer's frame does nothing, because the problem depends only on the relative angle $\theta$. Neither does fixing the aim while the needle tumbles freely, nor aiming uniformly while the needle stays locked to its flight direction, since in both cases the marginal law of $\theta$ is uniform. This is exactly the non-identifiability of Theorem 3.19: the estimate sees only the even cosine part of the marginal law, not how that law was generated. A radial aim toward the thrower is unbiased only if the landing pattern is rotationally symmetric about the observer; with a one-sided distant thrower the angles concentrate near a single direction and the estimate diverges (simulation $203.97$, script `fixed_orientation.py`). What matters is directional concentration, not viewing angle.

**Remark (same mechanism, opposite direction).** Proposition 3.22 and the fixed-direction bias of Section 4.3 are two faces of one identity. In dart throwing the orientation law supplies $\mu_f=|\sin\alpha|$ and the estimator inverts the isotropic constant $\mu_u=2/\pi$, so the bias is $\mu_u/\mu_f-1$. In fixed-direction slicing the specimen supplies $\mu_{\rm eff}=\mathrm{TV}_y/L$ and the estimator multiplies by $1/\mu_u$, so the bias is $\mu_{\rm eff}/\mu_u-1=(\pi/2)\,\mathrm{TV}_y/L-1$. The ratios are reciprocal because one solves for $\pi=2/\mu_u$ and the other for a length. Both vanish precisely when the effective functional equals $2/\pi$.

In one sentence: **a single locked direction can be made unbiased, but only at $\alpha^*=\arcsin(2/\pi)$, and randomness in the aim matters only through the marginal angle law it creates.**

---

## 3.10  Chapter Summary

This chapter repositions Buffon's needle from an antique $\pi$ game into **a Monte Carlo experiment that can be optimized with full rigor**. Its outputs:

- **Exact variances** of both estimator families by the delta method (Lemmas 3.1, 3.2), with the classic variance valid for **every** $r$ including multi-crossing;
- A proof of the **Domination Theorem 3.3**: the angle-averaging estimator's variance never exceeds that of any crossing-counting estimator, long needles only approach it asymptotically, never overtake, correcting the "longer is better" intuition;
- A proof that **antithetic sampling is strictly harmful** (Lemma 3.4), verified to machine precision;
- A **circularity characterization of control variates** (Lemma 3.5 + Theorem 3.6): the oracle version saves $41\%$ of variance but depends on the known $2/\pi$, while any data-driven pilot loses a factor $\sqrt2$;
- The **closed form** $N\sin(\pi/N)$ for stratification, with error $-\pi^3/6N^2$, identified as **Archimedes' polygonal quadrature**, exposing the "optimal random experiment → deterministic geometry" duality;
- The **complete distribution** of the crossing count (Lemma 3.7 + Corollary 3.8) and the **over-dispersion phase transition** (Theorem 3.9, threshold $r_*\approx6.440$, strong over-dispersion for large $r$, the Poisson approximation valid at a single point only);
- The **efficiency theorem** (Theorem 3.11): the angle-averaging estimator is the unique UMVU estimator within the robust unbiased class, attains the Cramér–Rao bound, and is **absolutely optimal** among "estimate $\pi$ from angles" schemes;
- The **complete Buffon–Laplace grid solution** (Section 3.8): the grid identity and double domination (Theorem 3.13) push the variance floor to $0.0943/N$, a **24.5-fold** improvement, consistent with 3.11;
- A **design principle** (Propositions 3.15–3.16): the offset-family closed form $\hat\pi(\delta)=N\sin(\pi/N)/\cos(\pi(2\delta-1)/N)$ shows the Archimedean midpoint is **not** design-optimal, the Gauss offsets $\delta_\pm$ are the class's unique $O(N^{-4})$ designs (uniqueness + sign partition; Figure 3.3 summarizes all results);
- **Anisotropic throwing** (Section 3.9): direction-biased throwing biases both estimator families **simultaneously** and identically, $\hat\pi\to2/\mu_f$ (Theorem 3.17), the bias is driven only by the even cosine harmonics of $f$, odd harmonics and sine terms being non-identifiable (Lemma 3.18, Theorem 3.19), a corrected estimator built from angle-sample moments cuts the bias by 2–3 orders of magnitude (Theorem 3.20, Tables 3.8–3.9), and the orthogonal grid is **exactly immune** to first-order anisotropy (Proposition 3.21), the grid's advantage extends from variance to robustness;
- **Locked orientation** (Section 3.9.1): dart-style throwing with a fixed angle $\alpha$ gives $\hat\pi\to2/|\sin\alpha|$ for every $r$, with a **unique unbiased angle** $\alpha^*=\arcsin(2/\pi)\approx39.54^\circ$ (Proposition 3.22, Table 3.10), the perpendicular throw is the worst at $-36\%$; randomising the aim or the spin restores unbiasedness because only the marginal angle law enters, and the same reciprocal bias ratio links this to fixed-direction stereological slicing;
- Numerical verification of every claim by rerun-consistent Python scripts (Tables 3.1–3.9, `verify_final.py`, `grid_and_design.py`, `anisotropy_bias.py` and `anisotropy_grid.py`).

All of this constitutes a **systematic experimental design and fine-grained variance analysis** of the Buffon/Barbier framework, the "small, deep, rigorous, complete" genre, closing, together with the theory of Chapter 2 and the applications of Chapter 4, the loop "theory — optimization — application."

---

# Chapter 4  Real-World Application: Stereology and Home-Lab Verification

## 4.1 The Stereological Formula

The most direct real-world descendant of Buffon's needle is **stereology**: given a two-dimensional section image, overlay a family of parallel lines at spacing $d$, count the total number $I$ of intersections between the curves of interest and the lines, and the total curve length follows immediately.

The classical formula (Smith & Guttman, 1953; Cruz-Orive, 1997):

$$L_{\text{total}} = \frac{\pi}{2}\,d\,I,$$

where $d$ is the probe-line spacing and $I$ the **total number of intersections** between the line system and the curve (in density form, with $I_L = I\cdot d/A$ intersections per unit probe length over image area $A$, this reads $B_A=\tfrac\pi2 I_L$; see Section 4.4).

The derivation is the "dual" use of the noodle theorem: fixing the curve and randomizing the line family, a curve of length $L$ meets an isotropic random line family of spacing $d$ in $\mathbb E[I]=\tfrac{2L}{\pi d}$ points on average; inverting gives $L=\tfrac\pi2\,d\,\mathbb E[I]$, and replacing the expectation by a measured count yields the estimator. **The formula requires isotropy**: the curve must be uniformly oriented relative to the line family (or the family must be rotated several times and averaged). For strongly anisotropic specimens a fixed orientation produces systematic bias, quantified in Section 4.3 (biases up to $+26\%$). The theoretical root of this "non-isotropy $\Rightarrow$ systematic bias" phenomenon, the bias formula, non-identifiability, and the corrected estimator, is exactly Theorems 3.17–3.20 of Section 3.9 (a non-uniform line-family orientation is the dual of the $\theta\sim f$ setting there); the three-dimensional (plane-probe) version is Section 4.5.

## 4.2 Home-Lab Verification Experiments

### Experiment 1: the spaghetti method

Materials: a bundle of cooked spaghetti, a stiff board, a ruler, a pen.

Steps:
1. Draw parallel lines at spacing $d=1\text{ cm}$ on the board;
2. Randomly scatter the cooked noodles on the board, recording the number of strands and their placement;
3. Count all intersections $I$ between noodles and lines;
4. Estimate total length with $L_{\text{est}} = \frac{\pi}{2}\,d\,I$;
5. Remove the noodles, straighten them, and measure the actual total length $L_{\text{true}}$ with a ruler;
6. Compute the relative error $\frac{|L_{\text{est}}-L_{\text{true}}|}{L_{\text{true}}}$.

Expectation: with enough strands ($N\ge 50$) and sufficiently random spreading, the estimation error is typically $<10\%$.

### Experiment 2: the leaf-vein method

Materials: one intact leaf, a printer, a digital camera, image-analysis software (e.g. ImageJ).

Steps:
1. Print a transparent film with parallel lines at spacing $d$;
2. Overlay the film on a scan/photo of the leaf;
3. Count intersections $I$ between veins and lines;
4. Estimate total vein length with $L_{\text{est}} = \frac{\pi}{2}\,d\,I$;
5. Obtain the ground truth by manual tracing (or "Analyze Particles") in ImageJ;
6. Compare the errors.

### Experiment 3: the hand-drawn curve method

Draw a continuous random curve with a pen on white paper, photograph it, and overlay the grid lines as above. One can study how curves of different "wiggly-ness" (smooth curves vs fractal-style curves) affect the estimate.

## 4.3 Digital Validation: Unbiasedness, Isotropy, and Error Scaling

Physical experiments (Section 4.2) are limited by the randomness of manual placement and make systematic parameter sweeps hard. As a controlled baseline, this section implements the same experiment numerically (script `stereology_demo.py`, fixed seeds, reproducible in one run): each curve is discretized into a fine polyline (its true length known exactly analytically or from the polyline), a line family with random direction and random offset is overlaid, intersections are counted **exactly** by segment projection (no discretization error), and $L_{\text{est}}=\tfrac\pi2\,d\,I$ is computed. Five digital specimens are used: a circle (isotropic), the sinusoid $y=0.8\sin 3x$, a random Fourier curve, a Koch fractal curve (5 iterations, true length $3\cdot(4/3)^5$ known exactly), and a leaf-vein network (midrib + 12 side veins).

### 4.3.1 Quantifying the isotropy requirement

### Table 4.1  Fixed horizontal orientation vs 8-direction average ($d=L/20$, relative error % over 60 independent realizations)

| Specimen | True $L$ | Fixed orientation (theory) | Fixed orientation (empirical) | 8-direction average |
|---|---|---|---|---|
| circle | 6.283 | $+0.0\%$ | $+0.0\pm7.6\%$ | $+0.4\pm2.7\%$ |
| sinusoid | 7.448 | $+25.9\%$ | $+25.7\pm12.3\%$ | $+0.6\pm7.1\%$ |
| random curve | 6.336 | $+12.6\%$ | $+13.9\pm11.9\%$ | $+0.5\pm5.4\%$ |
| Koch curve | 12.642 | $-9.4\%$ | $-15.2\pm97.3\%$ | $-2.3\pm16.0\%$ |
| leaf veins | 17.046 | $-27.6\%$ | $-27.2\pm17.1\%$ | $+0.2\pm6.7\%$ |

The fixed-orientation bias has an exact theory: $\mathbb E[I\mid\text{fixed orientation}]=\mathrm{TV}_y/d$ with $\mathrm{TV}_y$ the total vertical variation $\sum|\mathrm{d}y|$ of the curve, so the relative bias is $(\pi/2)\,\mathrm{TV}_y/L-1$, matching the "theory" column (sinusoid $+25.9\%$ vs $+25.7\%$; leaf $-27.6\%$ vs $-27.2\%$). The circle is itself isotropic, hence unbiased in any orientation. After averaging over 8 random directions, every specimen's bias returns to $\approx0$, verifying unbiasedness in the isotropic sense. The Koch curve's fixed-orientation error distribution is extremely heavy-tailed ($\pm97\%$) because its crossing count is highly direction-sensitive, the very reason stereological practice prescribes multiple section orientations. This is the same bias mechanism as the locked-orientation dart experiment of Proposition 3.22, read from the opposite side: there the estimator inverts the isotropic constant and the bias is $\mu_u/\mu_f-1$, here it multiplies by it and the bias is $\mu_{\rm eff}/\mu_u-1$.

![Figure 4.1 Digital parallel-line length estimation](plot_stereology.png)

Figure 4.1: one random grid overlaid on each of four specimens, red dots mark the counted intersections, and the panel titles compare $\hat L$ with the true length.

### 4.3.2 Error scaling

### Table 4.2  Sinusoid specimen, 16-direction average, varying $d$ (60 realizations)

| $d$ | $\mathbb E[I]=2L/(\pi d)$ | mean error % | sd of error % |
|---|---|---|---|
| $L/10$ | 6.4 | $+0.61$ | 6.44 |
| $L/20$ | 12.7 | $-0.75$ | 4.84 |
| $L/40$ | 25.5 | $-0.21$ | 4.69 |
| $L/80$ | 50.9 | $+0.03$ | 4.30 |

The mean error stays near $0$ at every $d$ (unbiasedness), the error sd first decreases with $d$ and then plateaus at about $4\%$. The reason is intuitive: counting noise vanishes as $\mathbb E[I]\propto1/d$ grows, and the residual variance is dominated by **direction sampling**, at a fixed number of directions $J$, the fluctuation of the directional average is independent of $d$.

### Table 4.3  Sinusoid specimen, $d=L/40$, varying the number of directions $J$ (200 realizations)

| $J$ | mean error % | sd of error % | $J\cdot\mathrm{sd}^2$ |
|---|---|---|---|
| 1 | $+1.67$ | 18.13 | 329 |
| 2 | $+1.16$ | 12.97 | 336 |
| 4 | $+0.04$ | 9.37 | 352 |
| 8 | $-0.38$ | 6.44 | 332 |
| 16 | $-0.13$ | 3.98 | 253 |
| 32 | $+0.00$ | 3.38 | 365 |

$J\cdot\mathrm{sd}^2$ is approximately constant within $\pm15\%$, i.e. $\mathrm{sd}\propto1/\sqrt J$. The correct route to higher precision is therefore **more independent directions (or realizations)**, not an ever smaller $d$, matching the "many directions, many sections" design rule of practical stereology.

### 4.3.3 Accuracy expected in the physical experiments

The scaling laws translate directly to Section 4.2. For the spaghetti experiment: $d=1\,\mathrm{cm}$ and, say, 50 strands of length $\approx6\,\mathrm{cm}$ give $L\approx300\,\mathrm{cm}$, so $\mathbb E[I]=2L/(\pi d)\approx190$ and the counting noise alone yields a single-run relative error of about $1/\sqrt{190}\approx7\%$, consistent with the "$<10\%$" expectation of Experiment 1. Directionally biased specimens such as leaf veins, however, *require* rotating the line family (or using several sections) to avoid the systematic biases of Table 4.1.

## 4.4 Three-Dimensional Extension: the Cauchy–Crofton Surface Formula

The planar identity $B_A=\tfrac\pi2\,I_L$ is only the starting point of Buffon's idea in measurement science. Its **three-dimensional** form is stereology's main arena, and is again a sole consequence of "random probes + counting crossings."

**Proposition 4.1 (Cauchy–Crofton surface formula).** Let $\Sigma\subset\mathbb R^3$ be a rectifiable surface of area $S$, and let $w(L)$ be the number of intersections of $\Sigma$ with a random line $L$, under the standard invariant line measure $\mathrm{d}L=\mathrm{d}p\,\mathrm{d}\omega$ ($p$ the perpendicular offset, $\mathrm{d}\omega$ the direction element over the full unit sphere $S^2$). Then

$$S=\frac{1}{2\pi}\int w(L)\,\mathrm{d}L.$$

*Proof idea.* For a surface element $\mathrm{d}A$ with normal $\nu$, the measure of lines meeting it is $\int_{S^2}|\cos\theta|\,\mathrm{d}\omega\,\mathrm{d}A=2\pi\,\mathrm{d}A$ ($\theta$ the angle between the line direction and $\nu$; $\int_{S^2}|\cos\theta|\mathrm{d}\omega=2\pi$), integrating over area gives the claim. (Some texts measure directions on a hemisphere or count intersections with half weight, in which case the constant reads $1/\pi$.) $\square$

Check: for a sphere of radius $R$, $w=2$ on every line hitting the ball, so $\int w\,\mathrm{d}L=4\pi\int_0^R2\cdot2\pi b\,\mathrm{d}b=8\pi^2R^2$, and dividing by $2\pi$ gives exactly $4\pi R^2$. $\checkmark$

**Proposition 4.2 (Smith–Guttman duality in 3D).** In stereological notation, the **surface density** $S_V$ (area per unit volume) of any structure, vascular networks, cell membranes, pore interfaces, can be estimated unbiasedly by either a line probe or a plane probe:

$$S_V=2\,I_L,\qquad S_V=\frac{4}{\pi}\,B_A,$$

where $I_L$ is the number of intersections of a unit-length random line with the surface family, and $B_A$ is the curve-length density cut out of the surface family by a unit-area random plane.

**Relation to this paper.** The proof structure of Proposition 4.2 is identical to Chapter 2, first use linearity of expectation on a single surface element to compute its probability of being crossed by a random line, then integrate over area. In other words, **Buffon's linearity-of-expectation argument, lifted through two dimensions, grows directly into the bedrock of modern stereology and medical imaging.** In practice, 3D reconstruction from CT/MRI, non-destructive measurement of material porosity, and pathological assessment of tumor vascular density all rest on these two formulas.

**A parallel direction left open.** Exactly as in the 2D optimal-design chapter, the sampling variance of surface probes and quasi-Monte Carlo (low-discrepancy) acceleration remain open, the **space-curve** (capillary) counterpart is settled in the next section.

## 4.5 Buffon's Needle in Three Dimensions: Plane Probes, Capillary Length, and the Disappearance of π

The length formula $L=(\pi/2)dI$ of Sections 4.1–4.3 is planar: first cut the specimen into thin slices, then count intersections with a line family on each slice. But a capillary is a **space curve**, confocal, light-sheet and micro-CT imaging already deliver three-dimensional images, so slicing first throws information away and imports exactly the orientation bias quantified in Section 4.3. The question therefore becomes: **what is the formula when we throw the needle directly in 3D, and which configuration should we choose?**

**Choosing the configuration.** In the plane, "needle versus parallel lines" is the only natural choice, in space a segment can meet a family of **parallel planes** (codimension 1), a family of **parallel lines** (codimension 2), or a lattice. Length is measured with the codimension-1 probe (planes), precisely the natural slice direction of medical 3D imaging, while surface area is measured with lines (Proposition 4.1, Cauchy–Crofton). We treat the former here.

![Figure 4.2 Two 3D plane-probe configurations](plot_3d_probe.png)

Figure 4.2: (a) a single segment against parallel planes of spacing $d$, the expected crossing count is $L/(2d)$, governed by the half-projection $\frac{L}{2}|\cos\theta|$, (b) a space curve (capillary) crossing the same planes, count $I$ and estimate $\hat L=2d\,I$ without slicing.

**Theorem 4.3 (Buffon's formula in 3D).** Let a segment of length $L$ be thrown with an isotropically uniform orientation in $\mathbb R^3$, independently of a family of parallel planes of spacing $d$. Its crossing count $X$ satisfies
$$\mathbb E[X]=\frac{L}{2d}\quad(\text{any }L),\qquad P(X\ge1)=\frac{L}{2d}\quad(L\le d).$$
*Proof.* Let $\mathbf n$ be the plane normal and $\mathbf u$ ($|\mathbf u|=1$) the segment direction, and let $Y\sim U[0,d/2]$ be the distance from the centre to the nearest plane. Given $\mathbf u$, the expected number of intersections is $\frac{L}{d}|\mathbf u\cdot\mathbf n|$ (project the segment onto the normal and divide by the spacing). By LOTUS over the isotropic direction $\mathbf u$,
$$\mathbb E|\mathbf u\cdot\mathbf n|=\frac{1}{4\pi}\int_{S^2}|\cos\theta|\,\mathrm d\Omega=\frac12,$$
where $\theta$ is the angle between $\mathbf u$ and $\mathbf n$. Substituting gives the claim. $\blacksquare$

Note that **there is no π**. The planar derivation needs $\mathbb E|\sin\theta|=2/\pi$, and the π comes from averaging over a circle, on the sphere $\mathbb E|\cos\theta|$ is exactly $1/2$.

**Corollary 4.4 (A π-free length estimator).** $\hat L=2d\,\bar X$ is unbiased for $L$, for $L\le d$ the count $X$ is Bernoulli, so
$$\mathrm{Var}(\hat L)=\frac{4d^{2}}{N}\cdot\frac{L}{2d}\Big(1-\frac{L}{2d}\Big),\qquad \frac{\mathrm{sd}(\hat L)}{L}=\frac{1}{\sqrt N}\sqrt{\frac{2d}{L}-1}.$$
(At $L=d$ this is exactly $1/\sqrt N$. Note the target is the **length**, not π.) $\blacksquare$

**Proposition 4.5 (The dimensional ladder: where π went).** In $n$ dimensions, a segment of length $L$ thrown against parallel hyperplanes of spacing $d$ has $\mathbb E[X]=(L/d)\,c_n$ with
$$c_n=\mathbb E_{S^{n-1}}|\cos\theta|=\frac{\Gamma(n/2)}{\sqrt\pi\,\Gamma\big((n+1)/2\big)}.$$
Hence $c_2=2/\pi\approx0.6366$ (π appears), $c_3=1/2$, $c_4=4/(3\pi)\approx0.4244$, $c_5=3/8$. **π is not intrinsic to Buffon's problem but a trace of planar probe geometry**: for even $n$ the constant $c_n$ contains π, for odd $n$ it is rational, and three dimensions is the lowest dimension in which π disappears. This also explains why the planar stereological formula carries $\pi/2$ while the 3D plane-probe formula carries only $2$.

**Theorem 4.6 (3D anisotropic bias and its correction).** If the segment orientation follows a general distribution $f$ (no longer uniform on the sphere), write $\mu_f=\mathbb E_f|\cos\theta|$ and $\langle P_{2k}\rangle=\mathbb E_f[P_{2k}(\cos\theta)]$ with $P_{2k}$ the Legendre polynomials. Then
$$\mu_f=\frac12+\frac58\langle P_2\rangle-\frac{3}{16}\langle P_4\rangle+\frac{13}{128}\langle P_6\rangle-\cdots,$$
and the naive estimator $\hat L=2d\bar X$ has relative bias $2\mu_f-1=\frac54\langle P_2\rangle-\frac38\langle P_4\rangle+\cdots$. **Only even Legendre moments are visible**, the exact 3D counterpart of "only even cosine harmonics" in Section 3.9, with the same non-identifiability: odd-order anisotropy is invisible to plane counts.
The corrected estimator, using sample moments of the vessel tangents that 3D imaging already provides, is
$$\hat L_{\rm corr}=\frac{d\,\bar X}{\frac12+\frac58\langle\hat P_2\rangle-\frac{3}{16}\langle\hat P_4\rangle}.$$

### Table 4.4  Three checks of the 3D plane probe (script `buffon3d.py`, seed 20261029)

| Check | Setting | Theory | Simulation |
|---|---|---|---|
| (a) 3D Buffon formula | $L/d=0.25,\ 0.5,\ 1,\ 2,\ 4$ | $L/(2d)$ | deviation $-0.9\%$ to $+0.3\%$ |
| (b) anisotropy $\varepsilon=0.2$ | $f\propto1+\varepsilon P_2$ | bias $+5.05\%$ | $+5.32\%$; corrected $+0.26\%$ |
| (b) anisotropy $\varepsilon=0.4$ | same | $+9.99\%$ | $+10.06\%$; corrected $+0.06\%$ |
| (b) anisotropy $\varepsilon=-0.3$ | same | $-7.58\%$ | $-7.43\%$; corrected $+0.16\%$ |
| (c) space curve (capillary model) | true $L=28.648$, $d=0.25$ | $\mathbb E[I]=L/(2d)=57.3$ | 12 random orientations: $\bar I=58.25$, $\hat L=29.13$ ($+1.67\%$) |

**Remark (why planar sections are still standard in practice).** Theorem 4.6 shows that the 3D plane probe is unbiased in itself but **sensitive to specimen orientation**: capillaries in skeletal and cardiac muscle run along the fibres, so $\langle P_2\rangle\neq0$, and a badly chosen section direction reproduces the $+26\%$ bias of Section 4.3. The value of 3D imaging is not merely "no slicing" but that the tangent vectors become measurable, which makes the correction of Theorem 4.6 computable. This is precisely the "bias — non-identifiability — correction" triad of Section 3.9, transported to three dimensions.

In one line: **in the plane π is a constant, in space π is a trace. What survives the dimension change is "count × spacing = length."**

---

# Chapter 5  Conclusions and Outlook

## 5.1 Main Conclusions

The contributions of this paper were tabulated against the literature in Section 1.4, in one sentence, it rebuilds Buffon's needle from an antique $\pi$ game into a **rigorously optimizable statistical experiment** with a three-level characterization: relative optimality, distributional phase transition, absolute optimality. The main conclusions, chapter by chapter:

1. The Buffon crossing formula and Barbier's noodle theorem were re-proved in one stroke by linearity of expectation (yielding Barbier's constant-width perimeter theorem as a corollary);
2. Exact variance formulas, valid for every needle ratio $r=L/d$, were derived for the two Monte Carlo estimator families, and the **Domination Theorem** proved: the angle-averaging method is uniformly optimal, long needles only approach it and never overtake;
3. At the distribution level, the **over-dispersion phase transition** of the crossing count was established (threshold $r_*\approx6.44$; the Poisson approximation is valid at a single point only), together with the **Cramér–Rao absolute optimality** of the angle-averaging estimator;
4. When angles can be designed, the optimal experiment collapses to the closed form $N\sin(\pi/N)$, precisely Archimedes' polygonal method, control variates in this model are "circular with an oracle, a pure loss with a pilot," and antithetic sampling is strictly harmful;
5. The crossing-counting idea was transferred to the stereological length formula $L=\tfrac\pi2 dI$, quantitatively validated on five digital specimens for unbiasedness, the isotropy requirement (fixed-orientation biases up to $+26\%$) and the $\mathrm{sd}\propto1/\sqrt J$ error scaling, with home-lab verification schemes provided;
6. The Buffon–Laplace orthogonal grid was solved completely: the grid identity drops the variance floor to $0.0943/N$ (24.5× below the single line), and the offset-grid closed form shows the Archimedean midpoint is not design-optimal, Gauss-type offsets $\delta_\pm$ attain $O(N^{-4})$;
7. The uniformity assumption implicit throughout was lifted and analyzed (Section 3.9): direction-biased throwing biases both estimator families simultaneously and identically, $\hat\pi\to2/\mu_f$ (Theorem 3.17), the bias comes only from the even cosine harmonics of $f$, odd harmonics being non-identifiable (Lemma 3.18, Theorem 3.19), a corrected estimator from angle-sample moments cuts the bias by 2–3 orders of magnitude (Theorem 3.20), and the orthogonal grid is exactly immune to first-order anisotropy (Proposition 3.21), the grid's advantage extends from variance to robustness;
8. The length formula was lifted to three dimensions (Section 4.5): a segment thrown against parallel planes has expected crossing count **exactly $L/(2d)$**: π disappears, and the dimensional ladder $c_n=\Gamma(n/2)/(\sqrt\pi\,\Gamma((n+1)/2))$ shows that π is merely a trace of planar probe geometry (rational constants in odd dimensions). Three-dimensional anisotropy acts only through **even Legendre moments** (Theorem 4.6), and tangent-vector sample moments cut a $5$–$10\%$ bias to below $0.3\%$; the space-curve (capillary) experiment gives a $+1.67\%$ length error (Table 4.4).
9. The locked-orientation extreme of anisotropic throwing was solved (Section 3.9.1): dart-style needles held at a fixed angle $\alpha$ give $\hat\pi\to2/|\sin\alpha|$ for every needle ratio $r$, with a **unique unbiased angle** $\alpha^*=\arcsin(2/\pi)\approx39.5402^\circ$ (Proposition 3.22, Table 3.10), while the perpendicular throw underestimates by $36\%$. Rotating the frame or randomising the aim or spin leaves the marginal angle law uniform and restores unbiasedness, and the same reciprocal bias ratio identifies fixed-direction stereological slicing as the dual problem (Section 4.3).

## 5.2 Limitations and Future Work

- This paper treats the parallel-line and orthogonal-grid settings in full (Section 3.8), **general lattices**, triangular grids, rectangular grids with unequal spacings, randomly superposed families, remain open in terms of their variance floors and design optimality;
- The digital experiments validate the statistical properties of the formulas, the physical part remains a small-scale home verification, and future work could apply the method to **microscope images** (epidermal cell walls, vascular sections) for genuine stereology, the effect of an angle-biased throwing device is now quantified in Section 3.9 (bias formula, non-identifiability, corrected estimator), while a complete identifiability characterization for **general** orientation densities is left to later work;
- The generality of variance-reduction techniques (stratification, antithetic, control variates) for curve-length estimation can be explored further;
- The 3D Cauchy–Crofton formula of Section 4.4 and the plane-probe length formula of Section 4.5 can be pushed along the same "optimal experiment design" lines, probe-sampling variance and **quasi-Monte Carlo (low-discrepancy) acceleration**, a full identifiability analysis of 3D anisotropy (higher Legendre moments, non-axisymmetric distributions) is also left open;
- The locked-orientation kernel $1/|\sin\alpha|$ of Section 3.9.1 also governs slant-path radiative transfer: in the layered sunset-glow model of Capture101 a ray crosses a horizontal cloud slab with amplification $m=1/\sin\alpha_{\rm eff}$, and the unique unbiased Buffon angle $\alpha^*=\arcsin(2/\pi)$ is exactly where $m=\pi/2$, the Barbier constant of Section 4. This is a structural analogy between two independent measurement problems, recorded as a cross-domain echo, not a shared theorem;
- The over-dispersion phase transition of Section 3.7 points to a statistical inverse problem: recovering the hidden line spacing $d$ and grid orientation from crossing-count samples (its identifiability analysis is left to later work).

## 5.3 Recommendations for Practice

- **If angles can be recorded, use the angle-averaged estimator.** It needs no crossing judgment, its variance $1.519^2/N$ is independent of needle length, and it dominates counting (§3.3).
- **If a physical device is used, design the angles instead of randomising them.** Equally spaced angles recover Archimedes' $N\sin(\pi/N)$, the Gauss offsets $\delta_\pm$ reach $O(N^{-4})$ (§3.8).
- **For sections, average over at least eight independent directions.** A fixed orientation can bias a leaf-vein-like specimen by about $27\%$, averaging removes the bias and shrinks the error like $1/\sqrt J$ (§4.3).
- **Record the orientation distribution.** With the sample moments, the anisotropy correction of §3.9 (2D) or §4.5 (3D) costs almost nothing and removes a bias that would otherwise be mistaken for noise.
- **For 3D imaging, count plane crossings.** $\hat L=2d\bar X$ needs neither slicing nor π, when vessels are aligned, correct with the Legendre moments of §4.5.

---

## References

**Classics**
- Buffon, G.-L. L. (1777). *Essai d'arithmétique morale*. Paris.
- Laplace, P. S. (1812). *Théorie analytique des probabilités*. Paris.
- Barbier, E. (1860). Note sur le problème de l'aiguille et le jeu du joint couvert. *Journal de Mathématiques Pures et Appliquées*, 2e série, 5, 273–286.

**Stereology**
- Delesse, A. (1848). Procédé mécanique pour déterminer la composition des roches. *Annales des Mines*, série 4, 13, 379–388.
- Smith, C. S., & Guttman, L. (1953). Measurement of internal boundaries in three-dimensional structures by random sectioning. *Journal of Metals*, 5(1), 81–87 (also *Trans. AIME*, 197, 81–87).
- Cruz-Orive, L. M. (1997). Stereology of single objects. *Journal of Microscopy*, 186(2), 93–107.

**Monte Carlo, methodology, and the Lazzarini controversy**
- Metropolis, N., & Ulam, S. (1949). The Monte Carlo method. *Journal of the American Statistical Association*, 44(247), 335–341.
- Hammersley, J. M., & Handscomb, D. C. (1964). *Monte Carlo Methods*. Methuen.
- Gridgeman, N. T. (1960). Geometric probability and the number $\pi$. *Scripta Mathematica*, 25, 183–195. (Compiles the historical needle-throwing results of Wolf (1850), Smith (1855), Fox (1884) and Lazzarini (1901).)
- Badger, L. (1994). Lazzarini's lucky approximation of $\pi$. *Mathematics Magazine*, 67(2), 83–91.

**Modern stereology, design theory, and simulation**
- Baddeley, A., & Vedel Jensen, E. B. (2005). *Stereology for Statisticians*. Chapman & Hall/CRC.
- Baddeley, A., Rubak, E., & Turner, R. (2015). *Spatial Point Patterns: Methodology and Applications with R*. CRC Press.
- Brown, D. L. (2017). Practical stereology applications for the pathologist. *Veterinary Pathology*, 54(3), 358–368.
- Dick, J., Kuo, F. Y., & Sloan, I. H. (2013). High-dimensional integration: the quasi-Monte Carlo way. *Acta Numerica*, 22, 133–288.
- Giles, M. B. (2015). Multilevel Monte Carlo methods. *Acta Numerica*, 24, 259–328.
- Kiefer, J. (1959). Optimum experimental designs. *Journal of the Royal Statistical Society: Series B*, 21(2), 272–304.
- Kroese, D. P., Taimre, T., & Botev, Z. I. (2011). *Handbook of Monte Carlo Methods*. Wiley.
- Mouton, P. R. (2011). *Unbiased Stereology: A Concise Guide*. Johns Hopkins University Press.
- Niederreiter, H. (1992). *Random Number Generation and Quasi-Monte Carlo Methods*. SIAM.
- Owen, A. B. (2013). *Monte Carlo Theory, Methods and Examples*. Stanford University (online book).
- Pukelsheim, F. (2006). *Optimal Design of Experiments*. SIAM.
- Schmitz, C., & Hof, P. R. (2005). Design-based stereology in neuroscience. *Neuroscience*, 130(4), 813–831.
- West, M. J. (2012). *Basic Stereology for Biologists and Neuroscientists*. Cold Spring Harbor Laboratory Press.

**Appendix A: Python simulation code**

Six scripts, all reproducible in one run with fixed seeds:
- `buffon_optimal_experiment.py`: the clean / classic / pilot-control-variate / antithetic / stratified estimators, generating Tables 3.1–3.5 and Figures 3.1–3.2;
- `verify_final.py`: audit script: short-needle closed forms, the numerical behavior of $R(r)$, the phase-transition threshold scan, closed-form PMF vs Monte Carlo, the Cramér–Rao numerics and bias magnitudes;
- `stereology_demo.py`: the digital parallel-line length estimation experiments of Section 4.3, generating Tables 4.1–4.3 and Figure 4.1;
- `grid_and_design.py`: audit of Section 3.8: the grid identity, grid-vs-line comparison (Table 3.6), and the offset-family closed form with the $O(N^{-4})$ Gauss offsets $\delta_\pm$ (Table 3.7).
- `fixed_orientation.py`: audit of Section 3.9.1: locked-orientation bias $2/|\sin\alpha|$, the unbiased angle $\alpha^*=\arcsin(2/\pi)$, randomised variants, and the stereological dual (Table 3.10);
- `make_paper_figures.py`: closed-form data plots for Figures 3.4–3.7 (phase transition, offset family, anisotropic harmonics, locked-orientation curve).

Run with:

```bash
python buffon_optimal_experiment.py
python verify_final.py
python stereology_demo.py
python grid_and_design.py
python fixed_orientation.py
python make_paper_figures.py
```

**Note on the origin of the question (not a bibliographic citation)**

The initial guess that motivates Section 3.4.2 came from everyday observation rather than from the literature: slicing a pizza through its center gives a fan of diameters, and a short video on the ancient "circle-cutting" (*gēyuán shù*) approximation of $\pi$ suggested treating those diameters as Buffon needles at regularly spaced angles. This personal line of thought is recorded in Section 1.1 rather than listed as a reference; the mathematical lineage of the polygonal method is Archimedes and Zu Chongzhi, and the formal sources for the needle problem, stereology and optimal design are cited above.
