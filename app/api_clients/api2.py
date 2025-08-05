import httpx
from xml.etree import ElementTree as ET

def fetch_api2(from_currency, to_currency, amount):
    try:
        xml_payload = f"""<XML><From>{from_currency}</From><To>{to_currency}</To><Amount>{amount}</Amount></XML>"""
        response = httpx.post("https://api2.com/convert", data=xml_payload, headers={"Content-Type": "application/xml"}, timeout=2.0)
        response.raise_for_status()
        root = ET.fromstring(response.text)
        result = float(root.findtext("Result"))
        return {"provider": "API2", "converted_amount": result}
    except Exception:
        return None