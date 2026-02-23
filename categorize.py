import re
import sqlite3
import pandas as pd

RULES = {
    "Groceries": [r"big bazaar|reliance fresh|d-mart|grocery|supermart"],
    "Food & Dining": [r"swiggy|zomato|restaurant|cafe|coffee"],
    "Transport": [r"uber|ola|metro|fuel|petrol|diesel|bus"],
    "Bills & Utilities": [r"electric|water|wifi|broadband|mobile recharge|dth"],
    "Shopping": [r"amazon|flipkart|myntra|ajio"],
    "Entertainment": [r"netflix|amazon prime|spotify|cinema|bookmyshow"],
    "Income": [r"salary|payout|refund|reimbursement"]
}

def classify(desc):
    d = desc.lower()
    for cat, patterns in RULES.items():
        if any(re.search(p, d) for p in patterns):
            return cat
    return "Uncategorized"

def run(db_path="db/expenses.db"):
    con = sqlite3.connect(db_path)

    df = pd.read_sql_query(
        "SELECT id, description, amount FROM transactions WHERE category_id IS NULL",
        con
    )

    cats = pd.read_sql_query("SELECT id, name FROM categories", con)
    name_to_id = dict(zip(cats["name"], cats["id"]))

    # Ensure categories exist
    for name in set(RULES.keys()) | {"Uncategorized"}:
        if name not in name_to_id:
            con.execute("INSERT INTO categories(name) VALUES(?)", (name,))
            con.commit()

    cats = pd.read_sql_query("SELECT id, name FROM categories", con)
    name_to_id = dict(zip(cats["name"], cats["id"]))

    for row in df.itertuples():
        cat = "Income" if row.amount > 0 else classify(row.description)
        con.execute(
            "UPDATE transactions SET category_id=? WHERE id=?",
            (name_to_id[cat], row.id)
        )

    con.commit()
    con.close()

    print("✅ Categorization complete")

if __name__ == "__main__":
    run()