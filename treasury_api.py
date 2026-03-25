"""US Treasury FiscalData API client."""
import requests

class TreasuryAPI:
    BASE = "https://api.fiscaldata.treasury.gov/services/api/fiscal_service"
    
    def get_debt(self, limit=10):
        url = f"{self.BASE}/v2/accounting/od/debt_to_penny"
        data = requests.get(url, params={"sort": "-record_date", "page[size]": limit}).json()
        return [{"date": r["record_date"], "debt": float(r["tot_pub_debt_out_amt"])} for r in data["data"]]
    
    def get_exchange_rates(self, currency="Euro Zone-Euro", limit=6):
        url = f"{self.BASE}/v1/accounting/od/rates_of_exchange"
        params = {"filter": f"country_currency_desc:eq:{currency}", "sort": "-record_date", "page[size]": limit}
        data = requests.get(url, params=params).json()
        return [{"date": r["record_date"], "rate": r["exchange_rate"]} for r in data["data"]]
