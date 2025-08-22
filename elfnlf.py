# coding: utf-8
import pandas as pd
addr = pd.read_csv('raw/AddrAddr_edgelist.csv')
addr = addr.drop_duplicates(ignore_index=True)
edges = addr.reset_index().rename(columns={'input_address':'source_id', 'output_address':'target_id', 'index':'edge_id'})
edges.to_csv('addraddr_dedup/edges.csv', index=False)

nodes = pd.concat([edges['source_id'], edges['target_id']], axis=0).unique()
nodes_df = pd.DataFrame(nodes, columns=['node_id'])
nodes_df.to_csv('addraddr_dedup/nodes.csv', index=False)

wallet_features = pd.read_csv('raw/wallets_features.csv')
# wallet features 
wallet_features_only = wallet_features.drop(columns=['Time step']).drop_duplicates().rename(columns={'address':'node_id'})
print(f"Addresses: {nodes_df.shape[0]}. Feature rows {wallet_features_only.shape[0]}")
wallet_features_only.to_csv('addraddr_dedup/nodes_features.csv', index=False)

# Wallet times
wallet_times = wallet_features[['address', 'Time step']].drop_duplicates()
wallet_times_gb = wallet_times.groupby('address')['Time step'].agg(set).rename('times').reset_index().rename(columns={'address':'node_id'})

for time in sorted(wallet_times['Time step'].unique()):
    time = int(time)
    wallet_times_gb[time] = wallet_times_gb.apply(lambda row: 1 if time in row['times'] else 0, axis=1)

wallet_times_gb = wallet_times_gb.drop(columns=['times'])
wallet_times_gb.to_csv('addraddr_dedup/nodes_times.csv', index=False)

# Wallet classes
# Classes: 1: illicit, 2: licit, 3: unknown.
wallet_classes = pd.read_csv('raw/wallets_classes.csv').rename(columns={'address': 'node_id'})
wallet_classes.to_csv('addraddr_dedup/nodes_classes.csv', index=False)
pd.DataFrame(wallet_classes[wallet_classes['class'] == 1]['node_id'].tolist(), columns=['node_id']).to_csv('addraddr_dedup/blacklist.csv', index=False)
#wallet_classes[wallet_classes['class'] == 1]['node_id'].to_csv('addraddr_dedup/blacklist.csv', index=False)
node_set = set(nodes_df['node_id'])
assert all([node_set == set(df['node_id']) for df in [wallet_features_only, wallet_classes, wallet_times_gb]])
