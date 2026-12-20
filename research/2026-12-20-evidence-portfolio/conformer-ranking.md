# Molecular conformer ranking — retrospective comparison and negative control
20 December 2026 • AI-assisted computational investigation • not peer reviewed

## Question
Can inexpensive physics-related descriptors improve ranking of computed electronic conformer energies under molecule-size transfer?

The recorded full feature ablation had 37,568 training, 80,185 validation and 32,424 test molecules. The raw-energy baseline had test mean regret 0.414896; the all-feature model had 0.376925 (9.15% reduction on this split). A composition-proxy-disjoint atomic-reference experiment recorded a gain of 0.046526 with group bootstrap interval [0.036204, 0.056707], but remained on the same retrospective dataset.

Crucial negative comparison: the later pairwise model scored mean regret 0.366374; a simpler direct comparator scored 0.366567. Their recorded difference was just 0.000192 with group interval [-0.007089, 0.007413]. Thus pairwise-model superiority was not demonstrated. The targets are DFT computational labels and not experimental energy measurements. The composition proxy is not exact scaffold grouping. No external-dataset claim is made.

The future evidence threshold is a frozen model, disjoint molecule/scaffold groups, an independent dataset with comparable target energies, and a predeclared regret comparison against the simple direct model. Retuning the same split is not sufficient.

Recorded source-summary digests: ablation f6c3a96559e787249d4ba89b694fe0db2774f572dcc5a39fad4e6329e3cf0c7; composition transfer b12759efdc0b9185cf087d6b3e821d6e25a0db7777430126ccea0ed91f214afd; comparator 16b7f572a440e51b6e968a13d29f6f5c14a83562de0963c81bfa6847acdf592d.

Dataset/literature references: https://doi.org/10.1038/s41597-022-01390-7 ; https://doi.org/10.1038/s41597-024-03521-8.
