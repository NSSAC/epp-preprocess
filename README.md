# Usage
1. Point your shell session to the location of the classifier library (must be >= v0.35): `export CLASS_DIR=/path/to/classifier-v0.35/`
1. Create a new folder for the raw data `mkdir -p raw`
2. Download the raw data from the source (https://drive.google.com/drive/folders/1MRPXz79Lu_JGLlJ21MDfML44dKN9R08l) and place it in `raw/`
3. Run the generation script `bash run.sh`.
    - Note: generating subgraph counts will use two processes. You may opt to using a SLURM job to parallalize this further.