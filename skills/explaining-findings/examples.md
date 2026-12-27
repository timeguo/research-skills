# Explanation examples

## Example 1: the dimensions of a matrix (explain with numbers)

**Before**

> One feature row is assembled per input period of $1/30$ s by concatenating the four 120 Hz frames of all $N_m$ nodes within that period; every column is standardized to zero mean and unit variance and a constant column is appended, forming the feature dataset $\mathbf{X}\in\mathbb{R}^{N_t\times(1+8N_m)}$, with $N_t$ the number of rows. A linear ridge regressor maps $\mathbf{X}$ onto the targets $\mathbf{Y}\in\mathbb{R}^{N_t\times K}$, $\hat{\mathbf{Y}}=\mathbf{X}\mathbf{W}$.

**After**

> One feature row is assembled per input period of $1/30$ s. Each row holds one bias entry equal to 1 and, for every node, 8 displacement entries, which are the $x$ and $y$ displacements (2 coordinates) at each of the four 120 Hz frames within that period ($4\times$ multiplexing). Every displacement column is standardized to zero mean and unit variance. Stacking the rows over the duration of the simulation forms the feature dataset $\mathbf{X}\in\mathbb{R}^{N_t\times(1+8N_m)}$, where $N_t$ is the number of $1/30$ s periods in the simulated duration ($N_t=3600$ for the 120 s record used here) and $1+8N_m$ is the number of features per row (289 for the initial design with $N_m=36$). A linear ridge regressor maps $\mathbf{X}$ onto the targets $\mathbf{Y}\in\mathbb{R}^{N_t\times K}$, which hold one column for each of the $K$ targets, as $\hat{\mathbf{Y}}=\mathbf{X}\mathbf{W}$. The weight matrix $\mathbf{W}\in\mathbb{R}^{(1+8N_m)\times K}$ has one row per feature and one column per target.

**Why it is better**: every dimension is counted out in words before the symbol appears. The reader can see where the 1 and the 8 in $1+8N_m$ come from (one bias, then 2 coordinates at 4 frames for each node) and what a row is (one period of $1/30$ s). Each size comes with a number from the actual run, so the reader can check the formula. The shape of $\mathbf{W}$ is written out and no longer has to be worked out from $\hat{\mathbf{Y}}=\mathbf{X}\mathbf{W}$.

## Example 2: magnetic energy derivation

**Before**

> **1. Energy.** Zhao et al. assume the elastomer has permeability μ0 and a fixed remanence, so it is a density of dipoles M = Br/μ0 that does not perturb the applied field. The potential energy of a dipole is −m·B. The remanence is convected by the deformation, Br_current = J⁻¹ F B̃r (their Eq. 3.3), so per unit reference volume (Eq. 3.8):
>
> ```
> ψ(F, x) = −(1/μ0) (F B̃r) · B(x)
> ```

**After**

(Excerpt. The section before it had already introduced $\mathbf{F}$, $J$, $\tilde{\mathbf{B}}_r$, $\mathbf{B}$ and $\mu_0$ one at a time, each with its unit and its name in the code.)

> **The fish as many small magnets.** A piece of the fish is a collection of small magnets with moment $\mathbf{B}_r/\mu_0$ per unit current volume, sitting in the undisturbed field $\mathbf{B}$. The energy per unit current volume is then (Zhao Eq. 3.7)
>
> $$W = -\frac{1}{\mu_0}\,\mathbf{B}_r\cdot\mathbf{B}$$
>
> Here $\mathbf{B}_r$ is the residual flux density in the current, deformed shape.
>
> **How the magnetisation follows the deformation.** The simulation stores $\tilde{\mathbf{B}}_r$ for the starting shape, so we need $\mathbf{B}_r$ in terms of $\tilde{\mathbf{B}}_r$. Zhao et al. assume that the magnetisation is carried along by the material in the same way as a material fibre: it rotates and stretches with $\mathbf{F}$. The total moment of a piece of material is then spread over its new volume, which gives a factor $1/J$ (Zhao Eq. 3.3):
>
> $$\mathbf{B}_r = \frac{1}{J}\,\mathbf{F}\,\tilde{\mathbf{B}}_r$$
>
> In words, if a piece of the fish rotates by $30^\circ$, its magnetisation rotates by $30^\circ$ with it.
>
> **Energy per unit starting volume.** A piece with starting volume $dV_0$ now has volume $J\,dV_0$, so its energy is $W\,J\,dV_0$. The energy per unit starting volume is therefore $\psi = J\,W$. Substituting the two equations above, the factors $J$ and $1/J$ cancel (Zhao Eq. 3.8):
>
> $$\psi(\mathbf{F}) = -\frac{1}{\mu_0}\,(\mathbf{F}\tilde{\mathbf{B}}_r)\cdot\mathbf{B}$$
>
> In words, $\mathbf{F}\tilde{\mathbf{B}}_r/\mu_0$ is the magnetic moment that the piece now carries, per unit starting volume, and the energy is minus its projection on the field. The energy falls when the piece turns toward the field.

**Why it is better**: the first version compressed three steps into one sentence and used $\mathbf{F}$, $J$, and two different remanences without saying what they are. The second version takes one step per paragraph, says why each factor appears (the $1/J$ from the changed volume, and its cancellation), cites the source equation for each step, and follows each equation with what it means in words.