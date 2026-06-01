import json
from typing import Any, Dict

try:
    import pandas as pd
except ImportError:
    pd = None

def process_data(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Transform input JSON.
    If pandas is available and payload contains a "records" list, compute numeric column means.
    """
    if pd is None:
        return {"status": "no_pandas", "original": payload}
    records = payload.get("records", [])
    if not records:
        return {"status": "empty", "original": payload}
    df = pd.DataFrame(records)
    summary = df.select_dtypes(include="number").mean().to_dict()
    return {"status": "processed", "summary": summary}
