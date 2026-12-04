import json,urllib.request,datetime as dt,subprocess
VN=dt.timezone(dt.timedelta(hours=7))
g=lambda u: json.load(urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"btc-check"}),timeout=20))
t=dt.datetime.now(VN).strftime('%H:%M:%S %d/%m')
okx=json.loads(subprocess.run(["curl","-s","-A","Mozilla/5.0","https://www.okx.com/api/v5/market/ticker?instId=BTC-USDT-SWAP"],capture_output=True,text=True).stdout)['data'][0]['last']
kr=list(g('https://api.kraken.com/0/public/Ticker?pair=XBTUSD')['result'].values())[0]['c'][0]
de=g('https://www.deribit.com/api/v2/public/ticker?instrument_name=BTC-PERPETUAL')['result']['last_price']
r=urllib.request.Request("https://api.hyperliquid.xyz/info",data=json.dumps({"type":"allMids"}).encode(),headers={"Content-Type":"application/json"})
hl=json.load(urllib.request.urlopen(r))['BTC']
bn=g('https://data-api.binance.vision/api/v3/ticker/price?symbol=BTCUSDT')['price']
print(f"Giá lấy lại {t}: OKX {float(okx):,.1f} · Kraken {float(kr):,.1f} · Deribit {float(de):,.1f} · HL {float(hl):,.1f} · Binance {float(bn):,.2f}")
