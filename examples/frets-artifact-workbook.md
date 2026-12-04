# FreTS Word guide example

## Evidence status and paper card

- **Paper** — *Frequency-domain MLPs are More Effective Learners in Time Series
  Forecasting*, by Kun Yi, Qi Zhang, Wei Fan, Shoujin Wang, Pengyang Wang,
  Hui He, Defu Lian, Ning An, Longbing Cao, and Zhendong Niu.
  [NeurIPS 2023 proceedings](https://papers.neurips.cc/paper_files/paper/2023/hash/f1d16af76939f476b5f040fd1398c0a3-Abstract-Conference.html).
- **Available and inspected** — The full conference PDF, decisive result and
  ablation tables, appendix, and official repository snapshot were inspected.
  [Conference PDF](https://papers.neurips.cc/paper_files/paper/2023/file/f1d16af76939f476b5f040fd1398c0a3-Paper-Conference.pdf).
- **Unknown** — No independent training run or benchmark reproduction was
  performed. Reported metrics remain paper-reported results.
- **Analyst** — This is a compact text demonstration of the content that should
  become a polished Word guide. The actual artifact should also include a
  separate one-page mind map.

## Stage 1 • Complete prerequisite bridge

Before the learner opens the paper, teach all prerequisites that are necessary
to understand the selected paper: forecasting window shapes, MLPs, DFT/rFFT,
complex multiplication, tensor axes, Parseval versus energy compaction,
convolution, and MAE/RMSE. Each lesson needs a mechanism, a small worked
example, its paper connection, and a boundary.

### Background • A two-layer multilayer perceptron (MLP)

**Problem.** Suppose a model should respond when the difference between two
measurements crosses a threshold. A single weighted sum plus a bias changes
at a fixed rate as one input varies. Stacking such affine operations still
gives one affine operation. An activation can make the response change only
after the threshold.

**Mechanism.** The hidden layer gives each hidden unit its own weights on the
inputs and adds a bias. Then ReLU turns a negative hidden value into zero and
passes positive values through. The output layer mixes the resulting hidden
values with another weighted sum and bias.

**Worked example.** For inputs `x₁ = 2` and `x₂ = 1`, use two hidden units and
one output:

1. Hidden values before activation are `2 − 1 − 2 = −1` and `2 + 1 = 3`.
2. Applying ReLU, `max(0, z)`, gives `h = (0, 3)`.
3. With output weights `(2, 1)` and bias `1`, the result is
   `y = 2 × 0 + 1 × 3 + 1 = 4`. With the activation removed the same weights
   give `2 × (−1) + 1 × 3 + 1 = 2`. ReLU removed the first unit's negative
   contribution in this example.

**Definition and shapes.** For a row of inputs `x`, compute
`h = ReLU(xW₁ + b₁)` and `y = hW₂ + b₂`. Here `x` is 1 × 2 (one example,
two features), `W₁` is 2 × 2 (input features by hidden units), and `b₁` and
`h` are 1 × 2 (one entry per hidden unit). `W₂` is 2 × 1 (hidden units by
output units), and `b₂` and `y` are 1 × 1.

**Paper connection.** In §3.2, Definition 1 and Eq. (6) define the update for a
frequency-domain MLP layer. Compare the order of operations there with what
you just computed for the hidden layer. [Read Eq. (6) on page 5](https://papers.neurips.cc/paper_files/paper/2023/file/f1d16af76939f476b5f040fd1398c0a3-Paper-Conference.pdf#page=5).

**Boundary.** The toy weights, dimensions, and ReLU are teaching choices.
FreMLP's equation uses complex frequency-domain quantities, and Eq. (7) spells
out the handling of the real and imaginary parts. What happens in the toy
calculation establishes no forecasting result.

**Background reading.** See §§6.3–6.3.1 for the hidden layer's affine step and
ReLU. [Goodfellow, Bengio, and Courville, *Deep Learning*, chapter 6](https://www.deeplearningbook.org/contents/mlp.html).

**Self-check.** With the same weights and biases, what is the output when
the inputs are `(4, 1)`?

## Stage 2 • Read the original with exact checkpoints

### `fremlp-01` • Trace one layer

- **Source** — NeurIPS 2023 conference PDF, printed page 5, §3.2
  “Frequency-domain MLPs,” Definition 1, Eq. (6), and the definitions
  immediately below it. [Open page 5](https://papers.neurips.cc/paper_files/paper/2023/file/f1d16af76939f476b5f040fd1398c0a3-Paper-Conference.pdf#page=5).
- **Read now.** Follow the layer update from its previous output to its new
  output. This is the shortest part of the method that lets you transfer the
  MLP calculation to the paper before reading the complex arithmetic.
- **Guiding question.** In Eq. (6), what expression is passed into the
  activation function at layer ℓ?
- **Status** — Active.
- **Learner-owned answer or notes** — Unanswered.
- **Questions I still have** — Unanswered.

## Stop before the review

Complete the reading checkpoints and write your own interpretation first. The
next section contains the full evidence review and may spoil the exercise.

## Stage 3 • Complete evidence review

- **Paper** — FreTS reports competitive aggregate forecasting results and uses
  channel and temporal ablations to support the value of both learners.
- **Analyst** — Table 2 does not literally support the sentence that FreTS beats
  every baseline in every setting. Counterexamples include Traffic at horizons
  48 and 96 and Electricity at 336; the exact metric and comparison condition
  must be stated.
- **Analyst** — Theorem 1 is an energy-preservation statement. It does not by
  itself establish energy compaction, denoising, or universal superiority.
- **Paper** — Appendix results show that the temporal learner can be more
  important at long horizons.
- **Unknown** — Without an independent run, the implementation-to-result chain
  and reported benchmark values have not been reproduced.
