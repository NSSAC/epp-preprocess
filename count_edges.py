
import pandas as pd
addr = pd.read_csv('raw/AddrAddr_edgelist.csv')
edges = addr.reset_index().rename(columns={'input_address':'source_id', 'output_address':'target_id', 'index':'edge_id'})
edges_dedup = edges.drop_duplicates(subset=['source_id', 'target_id'], ignore_index=True)
nodes = pd.concat([edges['source_id'], edges['target_id']], axis=0).unique()
nodes_df = pd.DataFrame(nodes, columns=['node_id']).reset_index().set_index('node_id')
for edges_df, pref in [(edges, 'dup_'), (edges_dedup, 'dedup_')]:
    in_count = edges_df.groupby(['target_id']).size().reindex(nodes_df.index, fill_value=0)
    out_count = edges_df.groupby(['source_id']).size().reindex(nodes_df.index, fill_value=0)
    total_count = (in_count+out_count)
    nodes_df[pref+'in'] = in_count
    nodes_df[pref+'out'] = out_count
    nodes_df[pref+'total'] = total_count

nodes_df.drop(columns=['index']).reset_index().to_csv('addraddr_dedup/nodes_degree_dup.csv', index=False)
