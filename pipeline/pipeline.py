import sys
import pandas as pd

print(sys.argv)
df = pd.DataFrame({"A": [1,2], "B": [3,4]})

df.to_parquet(f"output_day_{sys.argv[1]}.parquet")

print(f"job finished successfully for day = {sys.argv[1]}")
