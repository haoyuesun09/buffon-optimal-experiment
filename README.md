# Optimal Design of Buffon's Needle Experiment

**Linearity of Expectation, a Domination Theorem, and Stereological Applications**

Haoyue Sun (Jude) · Beijing No. 101 Middle School · 2026

[中文说明](README_CN.md)

> An open, reproducible manuscript released on GitHub. No journal submission, no DOI. Cite by repository URL and tag.

---

## Where the question came from

It started with a pizza.

Slicing a pizza through its center gives a fan of diameters all meeting at one point. Around the same time I watched a short video showing the ancient "circle-cutting" idea (*gēyuán shù*, Archimedes' polygonal method, brought to extraordinary precision by Zu Chongzhi): inscribe triangles and polygons in a circle, use trigonometry, and squeeze out $\pi$.

The two images collided: **what if those pizza diameters were treated as Buffon needles, thrown not at random but at regularly spaced angles? Would a new special constant, some numerical coincidence hiding in the angles, appear?**

That small dinner-table guess turned out to contain the whole paper:

- Regularly spaced angles are exactly the stratified design of Section 3.4.2, whose closed form $\hat\pi_{\text{strat}} = N\sin(\pi/N)$ *is* Archimedes' polygonal approximation of $\pi$. The pizza and the ancient circle-cutting method were the same experiment seen twice.
- Pushing one step further (Section 3.8) shows that the obvious equally spaced grid is **not** optimal. The Gauss offsets $\delta_\pm = (1\pm 1/\sqrt3)/2$ cancel the leading $N^{-2}$ error and reach $O(N^{-4})$. A special value did appear, just not the one I expected.
- Asking why $\pi$ appears in the probability formula at all led to the deeper pivot: the core object is not estimating $\pi$ but **measuring curve length by counting crossings**, which connects directly to stereology (counting capillaries on a pathology section).

The full origin story is written into the Abstract and Section 1.1 of the manuscript, and recorded as a non-bibliographic author's note at the end of the References.

---

## What the paper proves

1. **One key tool.** Linearity of expectation gives both the Buffon crossing formula $P = 2L/(\pi d)$ and Barbier's noodle theorem in a few lines.
2. **Domination theorem.** For every needle ratio $r = L/d$ (including $L > d$), the angle-averaging estimator has variance no larger than any crossing-counting estimator; long needles only approach it asymptotically, never overtake it. This corrects the "longer is better" intuition.
3. **Distributional results.** The crossing count has a closed-form PMF, and its variance-to-mean ratio crosses 1 at a unique phase transition $r_* \approx 6.4403$; the Poisson approximation is exact at that single point only.
4. **Absolute optimality.** The angle-averaging estimator is the unique UMVU in the robust unbiased class and attains the Cramér–Rao lower bound. Antithetic sampling is strictly harmful; control variates are circular (oracle helps, pilot loses by $\sqrt2$).
5. **Optimal design.** Stratified angles give $N\sin(\pi/N)$, the Archimedean polygon formula; the orthogonal grid lowers the variance floor 24.5× ($2.3065/N \to 0.0943/N$); the Gauss offsets $\delta_\pm$ reach $O(N^{-4})$.
6. **Robustness.** Anisotropic throwing biases both estimator families by the same factor $2/\mu_f$, driven only by even cosine harmonics; a moment-based correction removes 2–3 orders of magnitude of bias; the orthogonal grid is immune to first-order anisotropy; a locked orientation gives $\hat\pi \to 2/|\sin\alpha|$ with the unique unbiased angle $\alpha^* = \arcsin(2/\pi) \approx 39.5402^\circ$.
7. **Application and dimension.** Stereological length estimation $L = (\pi/2)dI$ is validated on five digital specimens; in 3D, a segment against parallel planes has expected crossing count $L/(2d)$ — **$\pi$ disappears**, and the dimensional ladder $c_n = \Gamma(n/2)/(\sqrt\pi\,\Gamma((n+1)/2))$ shows $\pi$ is a trace of planar probe geometry.

## Contents

| Path | Description |
|---|---|
| `paper/Paper_Buffon_Optimal_Experiment_English.pdf` | Main English manuscript |
| `paper/Paper_Buffon_Optimal_Design_ZH.pdf` | Main Chinese manuscript |
| `paper/Paper_Buffon_Optimal_Experiment_English_TOC.pdf` | English manuscript with table of contents |
| `paper/Paper_Buffon_Optimal_Experiment_English_Senior_Thesis_Style.pdf` | Senior-thesis typeset edition |
| `paper/*.docx` | Editable Word versions (EN / ZH) |
| `src/paper_Draft_en.md`, `src/paper_Draft_full.md` | Markdown sources of the manuscript |
| `figures/` | All 11 figures (PNG, including EN/ZH framework variants) |
| `code/` | Six fixed-seed Python scripts reproducing the tables and figures |
| `README_CN.md` | 中文说明 |

## Reproduce

```bash
pip install -r code/requirements.txt
python code/buffon_optimal_experiment.py
python code/verify_final.py
python code/stereology_demo.py
python code/grid_and_design.py
python code/fixed_orientation.py
python code/make_paper_figures.py
```

All random seeds are fixed; every numerical claim and figure in the manuscript is regenerated by these scripts.

## How to cite

This work is released as an open GitHub manuscript (no DOI, no peer-reviewed journal version). If you find it useful, cite the repository and tag:

> Sun, H. (2026). *Optimal Design of Buffon's Needle Experiment: Linearity of Expectation, a Domination Theorem, and Stereological Applications* (v1.0.0). GitHub repository: `haoyuesun09/buffon-optimal-experiment`. https://github.com/haoyuesun09/buffon-optimal-experiment

## License

- Manuscript text and figures: [CC BY 4.0](PAPER_LICENSE.md) (attribution required).
- Simulation and plotting code: MIT (see `LICENSE`).
