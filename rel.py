import pandas as pd
import numpy as np
import os

if os.environ.get('SPRINT1_DATA') is None:
    print("Please download and unarchive the sprint1-data tarball and run `export SPRINT1_DATA=/path/to/sprint1-data/")
    exit()
folder=os.path.join(os.environ['SPRINT1_DATA'], 'internal','epp')

nodes_df = pd.read_csv('nodes.csv')
print("AddrAddr nodes:", nodes_df.shape[0])


ranked_names = []
failed = []
with open(os.path.join(folder, 'AddrAddr-vertexRAnks-Birnbaum.txt'), 'r') as fin:
    for rank, name in enumerate(fin.readlines()):
        name = name.strip().split(' ')[1]
        ranked_names.append(name)
ranked_names_df = pd.DataFrame(ranked_names, columns=['name'])
print(f"Duplicated ranked nodes {ranked_names_df.duplicated().sum()}")
ranked_names_df = ranked_names_df.drop_duplicates(ignore_index=True).reset_index().rename(columns={'index':'rank'})
ranked_names_dict = dict(zip(ranked_names_df['name'], ranked_names_df['rank'])) 
print("Ranked nodes:", ranked_names_df.shape[0])
node_ids = set(nodes_df['node_id'])
not_in_graph = [name for name in ranked_names_df['name'] if name not in node_ids]
print(f"There are {len(not_in_graph)} ranked nodes that aren't in the node list")
nodes_df['rank'] = nodes_df['node_id'].apply(lambda x: ranked_names_dict.get(x, ranked_names_df.shape[0])+1)
unique_ranks = pd.DataFrame(np.sort(nodes_df['rank'].unique()))
unique_ranks_df = unique_ranks.reset_index()
unique_ranks_df['index'] = unique_ranks_df['index']+1
unique_ranks_map =dict(zip(unique_ranks_df[0], unique_ranks_df['index']))
nodes_df['rank'] = nodes_df['rank'].map(unique_ranks_map)
max_val = nodes_df['rank'].max()
min_val = nodes_df['rank'].min()
nodes_df['rel_centrality'] = 1-(((max_val)-(nodes_df['rank']))/(max_val-1))
assert nodes_df.sort_values(by=['rel_centrality', 'node_id'])['node_id'].equals(nodes_df.sort_values(by=['rank', 'node_id'])['node_id'])
nodes_df[['node_id', 'rel_centrality', 'rank']].rename(columns={'rank':'rel_rank'}).to_csv('rel_cen.csv', index = False)
 
