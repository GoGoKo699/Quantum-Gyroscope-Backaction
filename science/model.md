# Signal, reference and measured disturbance

Let $`j`$ be a positive half-integer or integer. The receiver holds a spin-$`j`$ system $`R`$ prepared in the coherent state $`\lvert R_{\mathbf n}\rangle=\lvert j,j\rangle_{\mathbf n}`$ along an unknown unit vector $`\mathbf n`$. It receives two labeled spin-half probes. The source chooses the order with equal probability:

```math
\begin{aligned}
\lvert\chi_+(\mathbf n)\rangle &= \lvert\uparrow_{\mathbf n}\rangle_1\lvert\downarrow_{\mathbf n}\rangle_2,\\
\lvert\chi_-(\mathbf n)\rangle &= \lvert\downarrow_{\mathbf n}\rangle_1\lvert\uparrow_{\mathbf n}\rangle_2.
\end{aligned}
```

The receiver knows the order prior and that the reference and signals share $`\mathbf n`$. Their common orientation is unavailable as a classical input. The two signals have zero total polarization for both orders. Reversing the axis exchanges the two order labels. A rotation-invariant pointer measurement of the two probes alone would therefore give identical distributions for the two labels.

## Two access schedules

In the joint schedule, one operation acts on $`R`$ and both probes and returns the same physical $`R`$. In the streaming schedule, the apparatus acts on $`R`$ and probe 1, discards probe 1, and only then accesses probe 2. The main streaming comparison retains all earlier classical outcomes and permits arbitrary later operations conditioned on them. A [separate comparison](streaming.md) allows an additional coherent system transforming trivially under rotations.

The angular-momentum-carrying systems at each operation are precisely $`R`$ and its available probe or probes. The interaction conserves all components of their total angular momentum. Every added pointer, classical record or ancillary system in this model carries the trivial representation of $`SU(2)`$. Thus the observable instrument can be represented by Kraus operators that commute individually with the collective rotations. Conversely, such Kraus operators admit an invariant isometry into a scalar environment, which can be extended to a unitary by completing each representation block. The [exact-return analysis](exact-return.md) also considers general covariant environments that can carry away angular momentum.

## Guess and return

The apparatus reports one of two labels in every run. For an intermediate or final record $`y`$, let $`p_+(y)`$ and $`p_-(y)`$ be its conditional laws. The best binary guess chooses the more likely hypothesis for each $`y`$. The contrast is

```math
\delta=2P_{\rm correct}-1=\mathrm{TV}(p_+,p_-).
```

Let $`\rho'_+`$ and $`\rho'_-`$ be the final reference density matrices, averaged over the instrument's entire classical record. The cost is

```math
D=1-\frac12 \sum_{s\in\{+,-\}}\langle R_{\mathbf n}\rvert\rho'_s\lvert R_{\mathbf n}\rangle .
```

Since the target is pure, its squared fidelity is the probability of returning to the initial highest-weight ray. The cost includes wrong guesses and every intermediate branch. Covariance makes both figures independent of the choice of $`\mathbf n`$, so the derivations use its representative $`\hat z`$. The frontier minimizes $`D`$ for a prescribed bias. An apparatus that has a higher usable bias can randomly degrade its reported guess without changing $`D`$.

The weak-bias variable is $`\delta`$, measured above the chance baseline. The joint proof also uses $`x=\delta/\sqrt{j/(j+1)}`$ to express the complete interval. The uniform expansions allow $`j\ge1/2`$ and sufficiently small $`\delta`$. The two input spins and the same initial gyroscope are charged in both schedules. Rates from repeated rounds would additionally depend on the input supply and the evolving gyroscope.
