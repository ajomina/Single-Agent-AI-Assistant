import pandas as pd
from datetime import datetime
import os


def generate_report(question, tool, summary):

    report = {

        "Timestamp": datetime.now(),

        "Question": question,

        "Tool Used": tool,

        "Summary": summary

    }

    df = pd.DataFrame([report])

    os.makedirs("reports", exist_ok=True)

    filename = f"reports/report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"

    df.to_csv(

        filename,

        index=False

    )

    return filename