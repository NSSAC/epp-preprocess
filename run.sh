# 3. Generate the ELFNLF files
python elfnlf.py
# Generate the edge counts
python count_edges.py
# Generate the reliability scores
python rel.py
# Generate centralities
python centrality.py --input edges.csv --output nodes_cen.csv
# Generate subgraph counts
mpirun -n 2 python ${CLASS_DIR}/sg_main_mpi.py --edges_file edges.csv --nodes_file nodes.csv --output nodes_sg_d2_s64.csv --sample_size " -1" --depth 1
# Alternatively, you can run this program using a cluster (e.g. slurm) and pass as many worker processes as you want as the argumetn for `-n`
