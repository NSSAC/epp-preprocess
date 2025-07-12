import requests
import pandas as pd
from datetime import datetime
from tqdm import tqdm
import time

class BTCTransactionFinder:
    def __init__(self):
        self.base_url = "https://blockchain.info/rawtx"
        self.headers = {
            'User-Agent': 'Mozilla/5.0'
        }
    
    def get_transaction_time(self, txid: str) -> dict:
        try:
            url = f"{self.base_url}/{txid}"
            response = requests.get(url, headers=self.headers)
            response.raise_for_status()
            data = response.json()
            
            return {
                'timestamp': datetime.fromtimestamp(data['time']).isoformat(),
                'block_height': data.get('block_height', None),
                'found': True,
                'raw_timestamp': data['time']
            }
        except Exception as e:
            print(f"Error with transaction {txid}: {str(e)}")
            return {
                'timestamp': None,
                'block_height': None,
                'found': False,
                'raw_timestamp': None
            }

    def process_transactions(self, txids: list) -> pd.DataFrame:
        df = pd.DataFrame(
            index=txids,
            columns=['timestamp', 'block_height', 'found','raw_timestamp']
        )
        df['found'] = False
        
        for txid in tqdm(txids):
            result = self.get_transaction_time(txid)
            df.loc[txid] = result
            time.sleep(0.1)  # Small delay between requests
            
        return df


def main():
    tx_features = pd.read_csv("txs_features.csv")
    # this is from Kaggle: https://www.kaggle.com/datasets/alexbenzik/deanonymized-995-pct-of-elliptic-transactions?resource=download
    deanom = pd.read_csv('txid_to_txhash.csv')
    ts_col = 'Time step'
    ts_values =tx_features[ts_col].unique().tolist()
    sampled = True
    ouput_file='tx_timestamps.csv'
    ### Sampled
    if sampled:
        samples = []
        for value in ts_values:
            samples.append(tx_features[tx_features[ts_col] == value].sample(n=3))
        df = pd.concat(samples, axis=0).sort_values(by=[ts_col]).merge(deanom, on='txId', how='left')
    else:
        df = tx_features.merge(deanom, on='txId', how='inner')
    txhashlist = df['transaction'].tolist()
    # Example transaction IDs to search for
    
    
    finder = BTCTransactionFinder()
    
    try:
        results = finder.process_transactions(txhashlist).reset_index().rename(columns={'index':'transaction'})
        cols = [c for c in results.columns]
        results = results.merge(df, on='transaction', how='left')
        results = results[[ts_col]+cols+['txId']]
        results.to_csv(ouput_file, index=False)
        print(f"\nResults saved to {ouput_file}")
        
    except KeyboardInterrupt:
        print("\nScript interrupted. Saving partial results...")
        results.to_csv('btc_results_partial.csv')

if __name__ == "__main__":
    main()
