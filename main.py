import os
line='BTC closes tomorrow at $51,240: reclaiming $50,000 after the Fed decision forces short covering, and spot ETF dip-buyers chase the breakout.'
print(line)
try:
    os.makedirs("/output",exist_ok=True)
    open("/output/entry.txt","w").write(line+"\n")
except OSError:
    pass
