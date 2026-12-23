"""Fetch World Bank WDI indicators (CC BY 4.0) -> data/wb/<code>.json (latest non-empty value per country, aggregates removed)."""
import json, os, time, urllib.request
INDICATORS = [
 "NY.GDP.PCAP.CD","NY.GDP.MKTP.CD","SP.DYN.LE00.IN","SP.POP.TOTL","SP.DYN.TFRT.IN",
 "EN.GHG.CO2.PC.CE.AR5","EN.ATM.CO2E.PC","IT.NET.USER.ZS","MS.MIL.XPND.GD.ZS","MS.MIL.XPND.CD",
 "SL.UEM.TOTL.ZS","FP.CPI.TOTL.ZG","ST.INT.ARVL","AG.LND.FRST.ZS","EG.FEC.RNEW.ZS",
 "SH.XPD.CHEX.PC.CD","EN.POP.DNST","SP.URB.TOTL.IN.ZS","SP.POP.65UP.TO.ZS","BX.TRF.PWKR.CD.DT",
 "SE.XPD.TOTL.GD.ZS","IT.CEL.SETS.P2","SP.DYN.CBRT.IN","NE.EXP.GNFS.ZS","GC.TAX.TOTL.GD.ZS",
 "SL.TLF.CACT.FE.ZS","AG.LND.TOTL.K2","EG.ELC.ACCS.ZS","SP.POP.GROW","NY.GNS.ICTR.ZS",
 "SP.POP.0014.TO.ZS","SH.MED.PHYS.ZS","EG.USE.ELEC.KH.PC","NY.GDP.MKTP.KD.ZG","SL.UEM.1524.ZS",
 "SP.DYN.IMRT.IN","FR.INR.LEND","PA.NUS.PPP","SI.POV.GINI","ST.INT.RCPT.CD",
 "SP.POP.TOTL.MA.ZS","SP.POP.TOTL.FE.ZS","SL.EMP.SELF.ZS","SL.AGR.EMPL.ZS","AG.LND.AGRI.ZS","ER.LND.PTLD.ZS","SG.GEN.PARL.ZS","IT.NET.BBND.P2","TX.VAL.TECH.MF.ZS"]
def get(url):
    for i in range(5):
        try:
            with urllib.request.urlopen(url, timeout=60) as r: return json.load(r)
        except Exception as e:
            print("retry", url, e); time.sleep(3*(i+1))
    raise SystemExit("failed "+url)
os.makedirs("shorts/data/wb", exist_ok=True)
meta = get("https://api.worldbank.org/v2/country?format=json&per_page=400")[1]
countries = {c["id"]: {"name": c["name"], "iso2": c["iso2Code"], "region": c["region"]["value"].strip()}
             for c in meta if c["region"]["value"].strip() != "Aggregates"}
json.dump(countries, open("shorts/data/wb/_countries.json","w"), indent=0, ensure_ascii=False)
for code in INDICATORS:
    res = get(f"https://api.worldbank.org/v2/country/all/indicator/{code}?format=json&per_page=20000&mrnev=1")
    if len(res) < 2 or not res[1]: print("empty", code); continue
    name = res[1][0]["indicator"]["value"]
    rows = [{"iso3": r["countryiso3code"], "country": r["country"]["value"], "year": int(r["date"]), "value": r["value"]}
            for r in res[1] if r["value"] is not None and r["countryiso3code"] in countries]
    json.dump({"code": code, "name": name, "source": "World Bank, World Development Indicators (CC BY 4.0)",
               "fetched": time.strftime("%Y-%m-%d"), "rows": rows}, open(f"shorts/data/wb/{code}.json","w"), indent=0, ensure_ascii=False)
    print(code, len(rows), name)
