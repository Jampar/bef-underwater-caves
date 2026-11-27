# Evaluating Beta Evidence Fields with Underwater Cave Sonar

Real-world evaluation of **Beta Evidence Fields (BEFs)** using AUV sonar data from the [Underwater Caves Sonar and Vision Data Set](https://cirs.udg.edu/caves-dataset/).

This repository applies [`beta-evidence-fields`](https://github.com/Jampar/beta-evidence-fields.git) to real mechanically scanned sonar observations collected by an AUV in an underwater cave environment.

## Evaluation

The repository is used to investigate:

- construction of Beta Evidence Fields from real scanning-sonar observations;
- synchronisation of sonar measurements with vehicle odometry;
- continuous occupied and free-space evidence;
- acquisition-state sampling and redundancy;
- occupancy mean, variance, evidence concentration, and spatial gradients;
- continuous spatial queries relevant to sensor-in-the-loop AUV autonomy.

The core BEF implementation is maintained separately in [`beta-evidence-fields`](https://github.com/Jampar/beta-evidence-fields.git).

## Dataset

The experiments use the **Underwater Caves Sonar and Vision Data Set** from the University of Girona.

Download and extract the required data with:

```powershell {preview="false"}
pixi run download-data
```

The downloaded dataset is stored under `data/` and is not tracked by Git.

## Setup

Install the environment with:

```powershell {preview="false"}
pixi install
```

The evaluation can then be run using the notebooks and experiments in this repository.

## Dataset Citation

When using the dataset, cite:

A. Mallios, E. Vidal, R. Campos, and M. Carreras, “Underwater caves sonar data set,” *The International Journal of Robotics Research*, vol. 36, pp. 1247–1251, 2017.