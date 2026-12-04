# Microbial Genome Assembly and Quality Assessment

**Tasnim Ansari | University of Maryland | BIOI621 Genome Assembly | Summer 2026**

## Overview

This academic portfolio explores microbial genome assembly and the relationship between sequencing read quality, assembly strategy and downstream annotation. The coursework included bacterial assembly workflows and high-performance computing on the UMD Zaratan cluster.

## Analysis objectives

- Evaluate the impact of read preprocessing on assembly contiguity.
- Compare de novo assembly strategies.
- Assess assembly quality beyond a single statistic such as N50.
- Examine downstream genome annotation and biological interpretation.

## Computational workflow

| Stage | Methods and tools |
|---|---|
| Read quality assessment | FastQC, MultiQC |
| Read preprocessing | BBduk |
| Assembly | SPAdes, MEGAHIT |
| Assembly evaluation | Contig counts, sequence lengths, N50, read mapping |
| Downstream assessment | Completeness, contamination and functional annotation |
| Computing | Linux, Conda, SLURM, Zaratan HPC |

## Study material

The coursework included a Shewanella genome assembly analysis. Original accession-level provenance, complete commands, assembly statistics and reports will be linked once verified against the original records. No unverified assembly statistics are presented as measured results.

## Supplementary analysis

The [FASTA statistics utility](scripts/assembly_stats.py) computes contig count, total sequence length, longest contig, N50 and L50 from an assembly FASTA file. This utility was developed during portfolio preparation, not represented as an original graded assignment.

```bash
python scripts/assembly_stats.py assembly.fasta
```

A synthetic fixture is included for demonstration. This is a documented coursework portfolio, not a validated end-to-end assembly pipeline. Original sequencing data and assembly outputs are not included.

[Research website](https://venusqueen.github.io/) · [Genome Assembly Algorithms](https://github.com/VenusQueen/Genome-Assembly-Algorithms)
