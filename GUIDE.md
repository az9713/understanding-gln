# Understanding GLₙ and the Langlands program

**1. Have we achieved a grand unification of mathematics?** No. Even if both `gln` and Jihao Liu’s function-field announcement check out, they would settle major parts of arithmetic Langlands while leaving other parts open. The program itself connects number theory, representation theory and geometry. It has no criterion for unifying all of mathematics.

**2. What is missing?** [The central claims of `gln`](#scope-of-the-langlands-claims) concern GLₙ over number fields. [Liu’s proposed transfer theorem](#if-both-results-check-out) reaches many more groups over function fields. Neither supplies general transfers between reductive groups over the rational numbers. Even where a transfer exists, identifying every representation that occurs and how often it occurs is a separate problem.

**3. What has `gln` contributed?** It has supplied a large, independently rechecked body of formal mathematics. The public comparison log identifies proofs for all 29 headline statements, including a direct reference to Mathlib’s ordinary Riemann hypothesis. The most ambitious claim is a two-way arithmetic correspondence for GLₙ over all number fields, together with broad functoriality. [The evidence](#what-has-been-verified) is strongest where the conclusion uses a standard definition directly. [The mathematical contributions](#what-the-repository-contributes) include results and definitions other researchers can already study and reuse.

This independent guide examines [revision `9924a35`](https://github.com/constantterm/gln/tree/9924a353b78b2920c20fdf585ae0e302d6206451) as of December 29, 2026. The entire guide, including the scope assessment and theorem index, is below. A [nine-page PDF companion](Understanding-gln.pdf) is available for offline reading.

## Starting sources

1. **[Dr. Samuel Allen Alexander’s video on the first post-millennium problem](https://www.youtube.com/watch?v=V0d_8sPp4ZA)** introduces John Baez’s proposal and discusses the community reaction. The discussion below follows the video transcript.
2. **[K-Theory’s *All of Langlands (my area) falls in one day?!*](https://www.youtube.com/watch?v=_YBJSYuv_NQ)** discusses local and global Langlands, illustrates reciprocity and asks how to check the definitions in Lean. A [timestamped transcript](https://youtubetotranscript.com/transcript?v=_YBJSYuv_NQ) is available.
3. **[The anonymous Lean repository, constantterm/gln](https://github.com/constantterm/gln)** supplies the formal definitions, theorem statements, proposed proofs and verification configuration.
4. **[@singularity_bly’s X post about prime gaps](https://x.com/singularity_bly/status/2124291463101981164)** concerns a separate result. Its linked paper illustrates why the hypotheses in a Lean theorem matter.
5. **[Jihao Liu’s December 28 announcement](https://x.com/JihaoLiu1/status/2137474081494581634)** links to [*Global Langlands functoriality over function fields*](https://jihaoliu.org/abs/2612.0205/), the likely second result in K-Theory’s video.

## Reading guide

- [What does GLₙ unify?](#the-main-idea)
- [What would `gln` alone settle?](#scope-of-the-langlands-claims)
- [What would Liu’s announcement add if both results check out?](#if-both-results-check-out)
- [A worked example you can check by hand](#one-curve-two-ways-to-count)
- [How reciprocity and the grand Riemann hypothesis fit together](#why-the-two-conjectures-fit)
- [Tour of the Lean repository](#how-to-read-the-repository)
- [The mathematical claims](#what-the-code-claims-to-prove)
- [What the repository contributes](#what-the-repository-contributes)
- [Andrew Sutherland’s independent checks and their limits](#what-has-been-verified)
- [The videos and the X post](#the-videos-and-the-x-post)
- [All 29 headline statements and their proofs](#all-29-headline-declarations)

## The main idea

> Equations over numbers    ↔    Automorphic forms
>
> At almost every prime, the two descriptions should give the same local data.

### What the claim means

Take a polynomial equation. Count its solutions using arithmetic modulo 2, then modulo 3, then modulo 5, and continue through the primes. The counts can seem erratic. In important cases a single highly symmetric function predicts them all. The [worked example](#one-curve-two-ways-to-count) shows how to check this by hand.

The **Langlands program** asks how far this agreement goes. GLₙ is the group of invertible n × n matrices. Varying n lets researchers study symmetries in every finite dimension. The repository targets this family over number fields, including the rational numbers.

### How much weight should the claims carry?

**The formal evidence is substantial.** The author used Lean, a language in which a computer can check each step of a proof. Andrew Sutherland reports a successful independent comparison between the stated problems and the proofs. His December 29 update records five passes, one check still running and two size limits. No checker rejected the proofs.

**The exact scope needs expert review.** A proof checker tests whether a conclusion follows from the stated assumptions. Mathematicians must also show that the definitions capture all the intended objects. This matters especially for the claims about motives and automorphic forms.

### Is it a grand unification of mathematics?

**No, if “mathematics” means the whole field.** The genuine unification is that geometry, arithmetic and analysis can describe the same information and transfer results between them. Even the full arithmetic GLₙ correspondence would leave other symmetry groups, other versions of Langlands and questions such as twin primes to be addressed.

**Sources and further reading**

- [Repository at 9924a35](https://github.com/constantterm/gln/tree/9924a353b78b2920c20fdf585ae0e302d6206451)
- [Abel Prize on Langlands](https://abelprize.no/abel-prize-laureates/2018)
- [Independent checks](https://math.mit.edu/~drew/gln/)

---

## Scope of the Langlands claims

**What would count as solving Langlands?** The program asks for a family of correspondences, along with rules for moving between them. The relevant questions are which groups, over which fields, and which operations the theorems cover. There is no agreed list of equally weighted conjectures that would make a percentage meaningful.

Here “checks out” means both that the formal proofs are valid and that experts confirm that their definitions and hypotheses express the intended mathematics.

### What would be settled for GLₙ over number fields?

| Question | What the formal statements would give |
|---|---|
| Can we go from arithmetic to automorphic forms and back? | [Adic reciprocity](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L23677-L23728) pairs semisimple geometric ℓ-adic Galois representations with algebraic isobaric automorphic data. It asserts existence in both directions and uniqueness up to equivalence. Irreducible arithmetic objects correspond to cuspidal building blocks. [The headline statements](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L37661-L37676) range over number fields and ranks. |
| Do the local and global descriptions agree? | The basic match compares eigenvalues at almost all primes. [Further clauses](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L37672-L37676) address local compatibility, including at primes above ℓ. The [local correspondence](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L8289-L8292) for GLₙ already has a classical theory. The reach of the global matching is what makes this striking. |
| Can one construct new automorphic forms from old ones? | [Algebraic lifts](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L32764-L32770) cover representations GLₙ(ℂ) → GLₘ(ℂ). The [laws of lifts](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L34511-L34513) include symmetric and exterior powers. There are also [transfers between families of general linear groups](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L33935-L33939) and [base change and automorphic induction](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L22936-L22949) across finite extensions of number fields. |
| What about forms outside the algebraic correspondence? | The project also proposes a [Langlands group and a description of cuspidal forms](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L37650-L37656) using its representations. This broader construction is distinct from assigning a geometric ℓ-adic Galois representation to each form. |

**A concrete example of functoriality.** Suppose a GL₂ form has local eigenvalues α and β at a good prime. Its symmetric square has three eigenvalues, α², αβ and β². Writing those numbers down at each prime is straightforward. Proving that one global GL₃ automorphic object realizes all those predictions is the hard part. This particular lift was already known. The generality of the proposed result is that one can perform the corresponding construction for arbitrary algebraic representations across ranks.

### What would gln alone leave open?

1. **Transfers for general reductive groups.** Symplectic, orthogonal, unitary and exceptional groups such as E₈ carry extra structure. Full functoriality asks about maps between the corresponding *L-groups*, which encode their dual symmetries and Galois actions. The project goes beyond GLₙ in specific ways. It gives [Arthur-type restrictions on spectral parameters](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L37469-L37478) and [temperedness under genericity and Iwahori fixed-vector hypotheses](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L37563-L37571) for split groups. These constraints leave open the general construction and classification of transfers.
2. **Packets and multiplicities.** For GLₙ a local parameter essentially picks out one representation. For other groups a parameter can pick out a family, called a packet. One must identify its members, determine which combinations across places occur globally and count how often they occur. Important cases are known separately. The GLₙ result alone does not supply a general answer.
3. **Different settings.** Global function fields, geometric Langlands on curves, and p-adic or mod-p Langlands have distinct formulations. Some have major theorems of their own. The use of geometric objects and ℓ-adic coefficients in this repository does not establish all those correspondences. See [Vincent Lafforgue on function fields](https://arxiv.org/abs/1209.5352), [Gaitsgory and Raskin on geometric Langlands](https://arxiv.org/abs/2405.03599) and [Frenkel’s introductory lectures](https://arxiv.org/abs/hep-th/0512172).

### Why embedding everything into GLₙ is insufficient

A symplectic group consists of matrices preserving a particular alternating form. If you forget the form, the matrices are still invertible. Going back is harder. Given an automorphic representation of a general linear group, you need a criterion for when it comes from the smaller group, a construction that realizes it there, and a way to distinguish all possible sources. This reverse step is called **descent**. It explains why solving GLₙ would give mathematicians powerful tools for other groups while leaving substantial problems to solve.

The grand Riemann hypothesis would be a further analytic achievement. It controls zeros of L-functions. It does not fill in the missing packets or transfers. Likewise, the separate result on prime gaps discussed below does not follow just from this correspondence.

---

## If both results check out

**The two results would settle much of global arithmetic Langlands for GLₙ and a major part of functoriality for other groups over function fields.** The function-field GLₙ correspondence was already known in its classical formulation. Liu’s proposed advance is the reach of the transfers. There is no meaningful percentage for that combination of results.

The best match for the manuscript [K-Theory shows at 2:55](https://www.youtube.com/watch?v=_YBJSYuv_NQ&t=175s) is Jihao Liu’s [*Global Langlands functoriality over function fields*](https://jihaoliu.org/abs/2612.0205/). The [December 28 announcement](https://x.com/JihaoLiu1/status/2137474081494581634) came a day before the video. The speaker describes roughly 2,500 pages and separate arguments for exceptional groups. The [community project](https://github.com/Deicyde/Langlands/blob/5c54330916602eecde2fa325ef16cfac3ec98c66/README.md) identifies a 2,596-page first version and traces those cases.

### What changes over each field?

A **number field** is the rational numbers ℚ or a finite extension. A **global function field** is the field of rational functions on a curve over a finite field. In 𝔽₅(t), the field of rational functions with coefficients taken modulo 5, the analogues of primes are irreducible polynomials in t, together with a place at infinity. For example, t² + 2 plays the role of a prime because it has no root modulo 5 and so cannot factor into linear terms.

| Setting | GLₙ in all ranks | Beyond GLₙ |
|---|---|---|
| Number fields, including ℚ | `gln` would give two-way reciprocity for the geometric and algebraic objects described [above](#scope-of-the-langlands-claims), plus transfers across ranks. | `gln` gives some constraints on split groups. General transfers between reductive groups over number fields would still need further work. |
| Global function fields, including 𝔽₅(t) | Drinfeld proved the classical correspondence for GL₂ and Laurent Lafforgue for arbitrary rank, matching irreducible Galois representations with cuspidal automorphic representations under the usual finite-order determinant and central character conditions. | Liu would give transfers from any connected reductive group to a quasi-split connected reductive target along a suitable map of L-groups, matching at every good place. |

[Vincent Lafforgue’s survey, pp. 1–2](https://arxiv.org/pdf/1803.03791#page=1) explains the earlier GLₙ result and [his own work on general reductive groups](https://arxiv.org/abs/1209.5352). He showed how to attach Galois parameters to the cuspidal automorphic spectrum over function fields. That direction starts with automorphic forms. **Reciprocity** also asks which arithmetic parameters arise. **Functoriality** asks how to move from automorphic forms on one group to automorphic forms on another.

### What is Liu proposing?

According to the [community project’s reading of Theorems 1.1 and 2.1](https://github.com/Deicyde/Langlands/blob/5c54330916602eecde2fa325ef16cfac3ec98c66/docs/STATEMENT.md#L3-L21), start with an irreducible automorphic representation π of a connected reductive group G. Choose a connected reductive target H that is **quasi-split** (it has a Borel subgroup defined over the base field) and an admissible map of L-groups r from ᴸG to ᴸH. This map tells us how to transform the local symmetry data, called *Satake parameters*.

> **The claim is that one global automorphic representation Π of H realizes all those local predictions simultaneously.** At every good place v, its Satake parameter is r applied to the parameter of π at v, up to conjugacy.

A place is good when the groups and map are unramified there and π has a vector fixed by a hyperspecial subgroup, the standard local symmetry condition. The proposed conclusion covers **every** such place, with a common fixed vector for the corresponding target subgroups. It allows wild ramification elsewhere without prescribing the transfer at those other places.

**Try changing just the field.** Take the split exceptional group E₈. Its dual group is again of type E₈ and [acts on its own 248-dimensional Lie algebra](https://arxiv.org/pdf/1605.01721#page=6). That action gives a map to GL₂₄₈. Over 𝔽₅(t), Liu’s claim would turn the predicted local data of an E₈ automorphic representation into a single GL₂₄₈ automorphic representation. Over ℚ, the same map makes sense, but Liu’s field hypothesis fails. The ability to work with GL₂₄₈ over ℚ in `gln` does not construct the transfer **from E₈**. This is why the two announcements cannot simply be combined to cover all groups over both fields.

### What would still be missing?

- **General functoriality over number fields.** The E₈ example illustrates the gap. Even over function fields, the stated theorem asks for a quasi-split target and specifies the match at good places. It leaves the precise behavior at ramified places to further results.
- **A full classification for general groups.** Producing one lift does not tell us whether it is unique or cuspidal, which members of a packet occur globally, or their multiplicities. The [project’s account of Theorem 4.11](https://github.com/Deicyde/Langlands/blob/5c54330916602eecde2fa325ef16cfac3ec98c66/roadmap/theorems/04.json#L370-L374) also describes how certain Galois parameters would give rise to cusp forms for split classical groups. That would be progress in the reverse direction, still short of a general classification.
- **Other formulations of Langlands.** Liu’s headline claim concerns arithmetic over function fields. [Geometric Langlands](https://arxiv.org/abs/2405.03599) asks for an equivalence of categories of geometric objects on a curve and has its own results. The two announcements also do not settle the separate p-adic and mod-p programs.

**How reliable is the comparison?** Liu [said the announcement had no Lean proof](https://x.com/JihaoLiu1/status/2137495594252042602). The manuscript site blocked direct access during this review, so the detailed scope above follows the community project’s provisional reading. At [revision `5c54330`](https://github.com/Deicyde/Langlands/blob/5c54330916602eecde2fa325ef16cfac3ec98c66/README.md#L9-L21), its authors reported that the translation still needed human review. The [main Lean proof ends in `sorry`](https://github.com/Deicyde/Langlands/blob/5c54330916602eecde2fa325ef16cfac3ec98c66/Functoriality/Main.lean#L23-L36), a placeholder for an unfinished proof. [Andrew Sutherland’s checks](#what-has-been-verified) apply only to `gln`. The comparison assumes that each proof is correct and that the detailed statements capture the intended mathematics.

---

## One curve, two ways to count

This known example of modularity illustrates the kind of agreement at stake. It predates gln and gives us a small test case for the larger idea.

> y² + y = x³ − x²
>
> The elliptic curve 11.a3 in the L-functions and Modular Forms Database (LMFDB).

### Count the points modulo 5

Use just the remainders 0, 1, 2, 3 and 4. As y runs through them, the left side gives 0, 2, 1, 2, 0. As x runs through them, the right side gives 0, 0, 4, 3, 3. Only 0 appears in both lists. There are two choices for x and two for y, so there are four pairs. Add the curve’s one point at infinity to get **five points**.

Call the count Nₚ. The quantity aₚ = p + 1 − Nₚ measures the difference from the baseline p + 1. At p = 5 we get 6 − 5 = **1**.

### Read the same number from a function

A modular form is a complex function with strong transformation rules. Here is the start of the power series of the weight 2, level 11 form labeled 11.2.a.a. Look for the coefficient of each term with a prime exponent.

> f(q) = q − 2q² − q³ + 2q⁴ + q⁵ + 2q⁶ − 2q⁷ + …

| Prime p | Points Nₚ | p + 1 − Nₚ | Coefficient of q to power p |
|---|---|---|---|
| 2 | 5 | −2 | −2 |
| 3 | 5 | −1 | −1 |
| 5 | 5 | 1 | 1 |
| 7 | 10 | −2 | −2 |
| 13 | 10 | 4 | 4 |

Direct counts at these five primes agree with the LMFDB series. The modularity theorem guarantees agreement at **every prime of good reduction**, meaning every prime except 11 for this curve. It is a GL₂ example because a two-dimensional symmetry of the curve gives a matrix with trace aₚ and determinant p.

**Sources and further reading**

- [LMFDB curve 11.a3](https://www.lmfdb.org/EllipticCurve/Q/11/a/3)
- [LMFDB modular form 11.2.a.a](https://www.lmfdb.org/ModularForm/GL2/Q/holomorphic/11/2/a/a/)
- [Baez’s introduction](https://johncarlosbaez.wordpress.com/2026/12/25/post-millennium-problem-1/)

---

## Why the two conjectures fit

At 3:16–4:57, Samuel Allen Alexander describes John Baez’s first proposed post-millennium problem. Baez joins two questions because an answer to one would let us use the other.

### How an L-function collects information

An L-function combines data from all primes into one function of a complex number s. For the [curve above](#one-curve-two-ways-to-count), each good prime contributes a factor 1/(1 − aₚT + pT²), with T equal to p raised to the power −s. Multiplying the factors collects the point counts. A **completed** L-function also incorporates data at infinity, including gamma factors.

### 1. Reciprocity identifies the function

A **motive** is, roughly, a piece of the information that cohomology extracts from a geometric shape. Baez asks about an irreducible piece M in degree k of a smooth projective variety over the rationals. Can we find a matching cuspidal automorphic representation π, a basic building block of harmonic analysis, with the same L-function after shifting the variable?

> L(M, s) = L(s − k/2, π)
>
> Baez asks for equality of the completed functions as well.

### 2. Grand Riemann locates the zeros

The ordinary Riemann hypothesis concerns the nontrivial zeros of one function, the Riemann zeta function. The grand version here predicts that zeros of completed cuspidal GLₙ L-functions in the unitary normalization lie on the line Re(s) = 1/2. Reciprocity alone does not give this extra information.

### What you gain by combining them

If the two completed functions agree and the automorphic zero has real part 1/2, then the geometric zero must satisfy Re(s) − k/2 = 1/2. Solving gives the predicted line for the motive.

> Re(s) = (k + 1)/2
>
> For k = 0 the line is 1/2. For the elliptic curve’s degree-one piece it is 1.

This shift explains why two valid statements of a Riemann hypothesis can put the critical line in different places. Always check which variable the author uses.

**Sources and further reading**

- [Baez’s two-part proposal](https://johncarlosbaez.wordpress.com/2026/12/25/post-millennium-problem-1/)
- [Video at 3:16](https://www.youtube.com/watch?v=V0d_8sPp4ZA&t=196s)
- [Clay on ordinary RH](https://www.claymath.org/millennium/riemann-hypothesis/)

---

## How to read the repository

Start at the end of Challenge.lean. The section named Results lists the claims. Then follow a claim into the solution and work backward to the definitions it uses.

| File or directory | What to look for |
|---|---|
| Challenge.lean | A 37,779-line specification. It imports Mathlib, defines the mathematical objects and states the headline results from line 37,621 onward. |
| comparator.json | Names the challenge and solution modules, 3,858 declarations to check, and the three permitted axioms. |
| Results/All.lean | The entry point for the solution. It imports Main, Definitions, Beyond and three additional modules. |
| Results/Main.lean | Assembles the first 24 headline proofs. Definitions.lean and Beyond.lean in the same folder contain the other five. |
| lakefile.toml and lean-toolchain | Describe the build, pin a Mathlib revision and select Lean 4.34.1. The build has eight default targets. |

### Where the mathematics lives

**AutomorphicForms, Reciprocity, ArtinConjecture and Functoriality** develop the objects on either side of the correspondence and the rules for transferring them. **Motives, PadicHodgeTheory, AbelianVarieties and AlgebraicGeometry** relate geometric objects to representations and local arithmetic.

**GaussianModel** includes a route to Riemann-type results through codes, flows and a Weil bound. **AnabelianGeometry** studies how arithmetic information can recover curves and their points. **PCurvature** concerns differential equations reduced modulo primes.

### Why “sorry” appears in the challenge

Lean allows a placeholder called `sorry` for a missing proof. Here the challenge supplies the questions and the solution supplies the proof terms. The relevant test is whether the solution establishes the same statements with only the permitted axioms. A count of placeholders in the challenge cannot answer that.

Scale at this revision • 129,497 Lean files including the challenge, about 18.2 million lines. Of 3,858 comparison targets, 29 are headline declarations and 3,829 are auxiliary. Some headline entries simply combine earlier results.

**Sources and further reading**

- [Challenge at Results](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L37619)
- [Comparator file](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/comparator.json)
- [Solution entry](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Results/All.lean)
- [Build configuration](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/lakefile.toml)
- [Toolchain](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/lean-toolchain)
- [Comparator documentation](https://github.com/leanprover/comparator)

---

## What the code claims to prove

AdicReciprocity asks for a match in both directions, a guarantee of uniqueness and a test for when an object is indivisible.

### A dictionary between symmetries and functions

A **number field** is a finite extension of the rationals, such as the rationals with the square root of 2 adjoined. Its absolute Galois group records ways to permute algebraic roots while preserving arithmetic. A **Galois representation** encodes those symmetries as matrices. On the other side, an automorphic representation describes how a family of highly symmetric functions transforms.

In lines 23,677–23,728, the arithmetic objects satisfy continuity, limited ramification and a local condition called de Rham. On the automorphic side the code singles out algebraic forms and allows sums of basic pieces. It compares **Frobenius eigenvalues** at all but finitely many primes. For the [curve above](#one-curve-two-ways-to-count), the sum of the two eigenvalues gives aₚ.

The code asks for a match in both directions, unique up to the appropriate equivalence. Irreducibility on the Galois side should correspond to cuspidality on the automorphic side. Other clauses address compatibility at exceptional primes. Together these claims go far beyond producing a few matching examples.

### What else would follow from the stated results?

| Target | Why it matters if the definitions align |
|---|---|
| Functoriality | Operations on symmetry data, such as tensor products, would produce corresponding automorphic objects. That would turn one match into many. |
| Ramanujan and Selberg | Local parameters would satisfy sharp size constraints. The real-place spectral bound (n³ − n)/24 gives 1/4 for n = 2, the celebrated Selberg threshold in the classical normalization. |
| Motives and Hasse–Weil | Cohomology of varieties would give automorphic L-functions. This would extend the kind of analysis available for the elliptic curve to a far wider range of geometric objects. |
| Section conjecture and p-curvature | Separate claims concern recovering rational points from group-theoretic data and detecting when differential equations become trivial on a finite cover. |

The theorem name “all representations” needs a domain. Transfers involving GLₙ and some results for split reductive groups do not by themselves supply all transfers for arbitrary reductive groups or the separate geometric Langlands program.

**Sources and further reading**

- [Geometric and Matching](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L23677-L23728)
- [Reciprocity](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L37658-L37676)
- [Ramanujan and Selberg](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L30948-L30958)
- [Sarnak’s background notes](https://web.math.princeton.edu/sarnak/FieldNotesCurrent.pdf)
- [Motives](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L26055-L26068)
- [Other groups](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Results/Beyond.lean)

---

## What the repository contributes

It helps to distinguish a proof of a specific mathematical statement, a proposed general theory, and the work that others have built on top of it.

### A concrete mathematical result we can identify

The [ordinary Riemann hypothesis clause](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L37634-L37637) uses a standard Mathlib proposition. The cited solution takes the zeta case over the rationals of a more general [Weil bound](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Foundations/Assembly/RiemannHypothesis.lean#L16-L19). The [construction behind that bound](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Foundations/Theta/Main.lean#L33-L49) uses objects the library calls codes and flows. The contribution here is a formal proof route inside a broader theory. [Sutherland’s earlier RH verification](https://math.mit.edu/~drew/grh/) predates this release, so the presence of RH in `gln` does not establish priority.

### Results whose full reach needs interpretation

The repository states both directions of reciprocity, transfers between GL groups, constraints on the sizes of local parameters, and zero locations for families of completed L-functions. It also treats motives, the section conjecture and p-curvature. If the formulations are equivalent to the classical ones, these would be major mathematical advances. The [index below](#all-29-headline-declarations) contains overlapping statements and combined results. Counting the rows as 29 newly solved conjectures would overstate the evidence.

A useful next check for any specific claim is to derive a familiar formulation from the repository’s definitions. For instance, the code’s Selberg expression gives 1/4 when n = 2. To recover the classical theorem, one must also show that the classical eigenfunctions fall within the quantified class and that the Laplacian has the same normalization.

### Examples of reuse already visible

- A [separate Lean audit](https://github.com/Deicyde/gln-langlands-audit/blob/df289f21394379bdc30aceff7bad61635c16ba4e/Solutions.lean#L116-L162) gives conditional deductions of ordinary, Dirichlet and Dedekind versions of RH from one of the library’s general statements. Its [transfer argument](https://github.com/Deicyde/gln-langlands-audit/blob/df289f21394379bdc30aceff7bad61635c16ba4e/Solutions.lean#L236-L255) compares local data at almost every prime. The upstream statements enter as assumptions.
- A [finite descent project](https://github.com/AkairoMono/finite-descent-section-conjecture/tree/dedf13741981044519d5c7e76348754e6d754d6f) uses the repository’s formulation of the section conjecture to study whether local information suffices to detect rational points on certain curves. Its authors describe a conditional formalization of a known implication.
- The [Gaussian core extraction](https://github.com/ghgit/gln-gaussian-core) isolates definitions and dependencies for smaller builds. This makes one portion of the proposed proof more accessible for review.

These projects illustrate what the formal statements let others do. Their existence alone cannot establish that every classical conjecture has been proved.

---

## What has been verified?

Lean checks a precise logical statement. The second question is whether that statement captures the mathematics a reader has in mind. Here the strength of the evidence varies by claim.

### What Andrew V. Sutherland did

[Andrew V. Sutherland at MIT](https://math.mit.edu/~drew/) published [verification files, machine logs and the proof export](https://math.mit.edu/~drew/gln/). His report identifies [commit `2e2c0bf`](https://github.com/constantterm/gln/commit/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474). Comparing the Git trees shows that [the later commit](https://github.com/constantterm/gln/commit/9924a353b78b2920c20fdf585ae0e302d6206451) added only the README. The Lean files are identical.

His central qualification is worth reading in his own words.

> Whether they say what their names suggest is a separate question, which these checks do not answer.

Here “they” refers to the formal statements. For example, a proof about all objects satisfying a technical definition can be correct even if the definition accidentally excludes cases that mathematicians intended to include.

Sutherland reports building and exporting the solution with networking disabled. A separate machine compiled the challenge independently using Mathlib. That machine checked the solution export without receiving the solution source files. The separation helps prevent a problem in the build environment from influencing the checks.

The first build encountered errors. The [published patch](https://math.mit.edu/~drew/gln/record/build-gln3/final/patch/patch.diff) removed one documentation command and four diagnostic commands. Sutherland says none changed a declaration. He also records allowing the build to continue after Lean simplifier panics. The subsequent kernel checks independently examined the resulting proof terms.

### What the logs show

| Report at 15:31 UTC on 29 Dec 2026 | Outcome |
|---|---|
| Passed | Challenge export, con-leche comparison, and rechecks by con-leche, nanoda and Lean paranoid. |
| Still running | Lean comparator. |
| No verdict | Two con-ron runs hit a size limit. Neither rejected a proof. |

The [con-leche log](https://math.mit.edu/~drew/gln/record/check-gln/Results-con-leche-compare/log) records **2,314,919 accepted solution declarations** including dependencies and **516 challenge placeholders justified by the solution**. Its 29 `Results.*` entries match the entire headline index. At 15:27:26 UTC, the [Lean paranoid log](https://math.mit.edu/~drew/gln/record/check-gln/Results-lean-paranoid/log) recorded “Lean default kernel accepts the solution”. The [timeline](https://math.mit.edu/~drew/gln/record/check-gln/timeline.txt) records the exit codes.

The five passes test different aspects of the same material. They are not a measure of the percentage proved. The two con-ron runs exceeded the checker’s capacity on the 99.7 GB export. Sutherland reported no rejections. His snapshot still listed the dedicated comparator as running. That check includes enforcement of the author’s permitted axiom list, `propext`, `Classical.choice` and `Quot.sound`. See the [live report](https://math.mit.edu/~drew/gln/) for subsequent changes.

### How to trace the ordinary RH proof

Ordinary RH appears as `_root_.RiemannHypothesis` at line 37,637. This refers directly to Mathlib’s definition. The solution at Main.lean lines 132–137 supplies `GaussianFoundations.Main.riemann`, which takes the zeta case of a Weil bound over the rationals. This is a concrete proof path a reader can trace.

### What would connect the code to Baez’s exact question?

For Baez’s proposal, the code uses projectors to isolate pieces of cohomology, and defines completed functions with poles removed and a shift for twists. One must show that Baez’s irreducible motives yield the intended cuspidal objects, with the correct factors even at bad primes and infinity. A matching name or equality at almost every prime alone does not do that.

**Checks for this guide.** The SHA-256 hashes of `Challenge.lean` and `comparator.json` match those published by Sutherland. The 29 headline statements match their solution declarations after normalizing whitespace. This review traced selected definitions and relied on the independent report for proof checking. It did not include a full rebuild or an audit of every mathematical definition.

**Sources and further reading**

- [Sutherland’s verification record](https://math.mit.edu/~drew/gln/)
- [Machine timeline](https://math.mit.edu/~drew/gln/record/check-gln/timeline.txt)
- [Mathlib RH](https://github.com/leanprover-community/mathlib4/blob/d13f23b723b8a846827a245b89c10fc7d3f11612/Mathlib/NumberTheory/LSeries/RiemannZeta.lean#L183-L186)
- [Zeta proof](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Foundations/RiemannHypothesisAndCodes.lean#L9)
- [Completed functions](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L22046-L22073)
- [Motive conditions](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L24421-L24432)

---

<a id="the-video-and-the-x-post"></a>

## The videos and the X post

Both videos discuss `gln`. The X post concerns a different Lean project, published more than a month earlier.

### What Alexander says in the video

The following timestamps refer to the transcript. At [1:48–2:03](https://www.youtube.com/watch?v=V0d_8sPp4ZA&t=108s), Dr. Samuel Allen Alexander flags the uncertainty around a fresh release. At [3:16–4:57](https://www.youtube.com/watch?v=V0d_8sPp4ZA&t=196s), he introduces Baez’s two-part proposal and describes a large part of Langlands conditionally. From [8:31](https://www.youtube.com/watch?v=V0d_8sPp4ZA&t=511s), he challenges speculation about who wrote the code. At [17:24–20:45](https://www.youtube.com/watch?v=V0d_8sPp4ZA&t=1044s), he reads and responds to comments about how far the results reach.

The claim about “most” of modern mathematics comes from a comment he reads. Alexander pushes back. The repository identifies its author as anonymous. Neither the transcript nor the repository establishes a specific person, AI model or budget.

**Baez’s own response matters.** On December 29 he wrote that the release begins the process he wants. His proposed standard includes accessible refereed papers, expert understanding and acceptance, and clear exposition. This is his candidate problem, separate from Clay’s official Millennium Prizes.

### What K-Theory means by “all of Langlands”

In [*All of Langlands (my area) falls in one day?!*](https://www.youtube.com/watch?v=_YBJSYuv_NQ), the opening discussion covers **two separate announcements**. At [0:34](https://www.youtube.com/watch?v=_YBJSYuv_NQ&t=34s) K-Theory distinguishes local fields, function fields and number fields. At [5:28](https://www.youtube.com/watch?v=_YBJSYuv_NQ&t=328s) the speaker distinguishes the verification status of the two projects. The [comparison above](#if-both-results-check-out) explains what Liu’s manuscript would add to the claims in `gln`.

- **The main claims.** At [12:20](https://www.youtube.com/watch?v=_YBJSYuv_NQ&t=740s) K-Theory singles out reciprocity and functoriality. At [13:04](https://www.youtube.com/watch?v=_YBJSYuv_NQ&t=784s) the speaker opens [`Reciprocity`](https://github.com/constantterm/gln/tree/9924a353b78b2920c20fdf585ae0e302d6206451/Reciprocity) and wonders how much of local Langlands is included. The [local correspondence statement](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L8289-L8292) is a better guide to its scope than a folder name.
- **Why the match matters.** At [21:10–22:50](https://www.youtube.com/watch?v=_YBJSYuv_NQ&t=1270s) K-Theory explains how counts of solutions modulo primes and Fourier coefficients can give the same L-function. The [worked example above](#one-curve-two-ways-to-count) lets you see the match at five primes.
- **What remains to check.** At [30:18](https://www.youtube.com/watch?v=_YBJSYuv_NQ&t=1818s) the speaker hesitates to call the number-field result alone a majority of Langlands. At [34:00](https://www.youtube.com/watch?v=_YBJSYuv_NQ&t=2040s) the speaker explains why checking definitions is demanding when each one depends on many others. At [1:36:00](https://www.youtube.com/watch?v=_YBJSYuv_NQ&t=5760s) K-Theory points viewers to [Andrew Sutherland’s verification work](https://math.mit.edu/~drew/gln/).
- **What happens to existing research.** At [6:01](https://www.youtube.com/watch?v=_YBJSYuv_NQ&t=361s) and [1:42:45](https://www.youtube.com/watch?v=_YBJSYuv_NQ&t=6165s) K-Theory explains that some of the speaker’s own research already assumes the correspondence. Proving that assumption could strengthen those results while leaving the questions they study intact.

The [transcript](https://youtubetotranscript.com/transcript?v=_YBJSYuv_NQ) contains errors in mathematical names and terminology. The timestamps link to the original recording. The discussion reflects an early reading of the release, and the [verification section](#what-has-been-verified) draws on Sutherland’s published logs.

### What the November 21 X post leaves out

The post by @singularity_bly, read via FxTwitter, announces a gap of at most 180 between consecutive primes infinitely often. Write H₁ for the smallest gap that occurs infinitely often. The linked paper by Sahibzada Allahyar and Theodoros Yianni states a conditional theorem.

> A1–A4 + numerical hypotheses    →    H₁ ≤ 180
>
> Theorems 1.1 and 1.2 in the linked November 21 preprint.

The authors say A4, an exponential-sum estimate, was unestablished. They report 182 under that same hypothesis and 186 without it at the time. The Lean theorem takes the analytic and numerical inputs as assumptions. The improvement from 182 to 180 is meaningful within that framework.

**Twin primes require H₁ = 2.** A bound of 180 leaves open which even gap recurs forever. There is no automatic way to keep reducing the bound. Controlling how primes are distributed on average is different from proving there are infinitely many primes p for which p + 2 is also prime.

The post’s opening reference to RH predates gln. Clay’s December 23 update discusses Levent Alpöge’s November 20 announcement and the work of reaching human understanding.

**Sources and further reading**

- [K-Theory’s video](https://www.youtube.com/watch?v=_YBJSYuv_NQ) and [transcript](https://youtubetotranscript.com/transcript?v=_YBJSYuv_NQ)
- [Samuel Allen Alexander’s video](https://www.youtube.com/watch?v=V0d_8sPp4ZA)
- [Baez’s December 29 reply](https://johncarlosbaez.wordpress.com/2026/12/25/post-millennium-problem-1/#comment-228530)
- [Clay update](https://www.claymath.org/news/millennium-prize-problems-update-2/)
- [Original X post](https://x.com/singularity_bly/status/2124291463101981164)
- [Linked paper, pp. 1–2](https://github.com/sahibzada-allahyar/math/blob/main/preprint/prime-gaps-180/prime_gaps_at_most_180.pdf)
- [Authors’ accompanying files](https://github.com/sahibzada-allahyar/math)

---

## All 29 headline declarations

Select a name to read the statement or the file at right to read the proof. Each declaration belongs to the Results namespace.

| Declaration | Challenge line | Solution line |
|---|---|---|
| [words](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L37621) | 37621 | [Results/Main.lean line 111](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Results/Main.lean#L111) |
| [cusp_forms_are_covers](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L37627) | 37627 | [Results/Main.lean line 122](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Results/Main.lean#L122) |
| [ramanujan_selberg](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L37630) | 37630 | [Results/Main.lean line 127](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Results/Main.lean#L127) |
| [riemann_hypothesis_standard_and_pairs](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L37634) | 37634 | [Results/Main.lean line 132](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Results/Main.lean#L132) |
| [base_change_induction_strong_artin](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L37639) | 37639 | [Results/Main.lean line 139](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Results/Main.lean#L139) |
| [purity_and_riemann_hypothesis](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L37643) | 37643 | [Results/Main.lean line 146](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Results/Main.lean#L146) |
| [eigenvalue_one_quarter_implies_artin](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L37647) | 37647 | [Results/Main.lean line 152](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Results/Main.lean#L152) |
| [cusp_forms_equiv_irreducible_representations](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L37650) | 37650 | [Results/Main.lean line 157](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Results/Main.lean#L157) |
| [functoriality_all_representations](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L37658) | 37658 | [Results/Main.lean line 170](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Results/Main.lean#L170) |
| [galois_to_automorphic](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L37661) | 37661 | [Results/Main.lean line 174](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Results/Main.lean#L174) |
| [riemann_hypothesis_automorphic_and_sato_tate](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L37664) | 37664 | [Results/Main.lean line 178](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Results/Main.lean#L178) |
| [automorphic_to_galois](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L37672) | 37672 | [Results/Main.lean line 190](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Results/Main.lean#L190) |
| [arithmetic_representations_de_rham](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L37677) | 37677 | [Results/Main.lean line 198](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Results/Main.lean#L198) |
| [weight_monodromy_theorem](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L37681) | 37681 | [Results/Main.lean line 203](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Results/Main.lean#L203) |
| [artin_type_implies_artin](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L37684) | 37684 | [Results/Main.lean line 208](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Results/Main.lean#L208) |
| [weights_zero_one_iff_abelian_varieties](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L37686) | 37686 | [Results/Main.lean line 211](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Results/Main.lean#L211) |
| [hasse_weil_smooth_proper](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L37692) | 37692 | [Results/Main.lean line 223](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Results/Main.lean#L223) |
| [section_conjecture_theorem](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L37699) | 37699 | [Results/Main.lean line 234](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Results/Main.lean#L234) |
| [p_curvature_theorem](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L37725) | 37725 | [Results/Main.lean line 280](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Results/Main.lean#L280) |
| [ramanujan](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L37730) | 37730 | [Results/Main.lean line 288](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Results/Main.lean#L288) |
| [riemannForMotives](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L37732) | 37732 | [Results/Main.lean line 289](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Results/Main.lean#L289) |
| [automorphyOfMotives](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L37734) | 37734 | [Results/Main.lean line 290](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Results/Main.lean#L290) |
| [grandRiemann](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L37736) | 37736 | [Results/Main.lean line 291](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Results/Main.lean#L291) |
| [eigenvalueOneQuarter](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L37738) | 37738 | [Results/Main.lean line 292](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Results/Main.lean#L292) |
| [points_are_zeros_definition](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L37753) | 37753 | [Results/Definitions.lean line 59](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Results/Definitions.lean#L59) |
| [shtukas_definition](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L37755) | 37755 | [Results/Definitions.lean line 62](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Results/Definitions.lean#L62) |
| [periodRings](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L37757) | 37757 | [Results/Definitions.lean line 65](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Results/Definitions.lean#L65) |
| [arthurForm](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L37770) | 37770 | [Results/Beyond.lean line 9](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Results/Beyond.lean#L9) |
| [genericTempered](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L37775) | 37775 | [Results/Beyond.lean line 15](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Results/Beyond.lean#L15) |

The entries `galois_to_automorphic`, `automorphic_to_galois` and `grandRiemann` cover both directions of reciprocity and the grand Riemann claim. For `grandRiemann`, follow the two propositions it combines. For `automorphyOfMotives`, follow the Galois and Hasse–Weil clauses. All source links use the same revision.

**Sources and further reading**

- [Commit 9924a35](https://github.com/constantterm/gln/commit/9924a353b78b2920c20fdf585ae0e302d6206451)
- [Results directory](https://github.com/constantterm/gln/tree/9924a353b78b2920c20fdf585ae0e302d6206451/Results)
- [Independent theorem atlas](https://github.com/EF-Code/gln-atlas)
