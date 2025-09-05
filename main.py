import pandas as pd
import re, string
import matplotlib.pyplot as plt

def normalize_text(s: str) -> str:
    s = s.lower().replace("\n", " ").replace("\r", " ")
    s = re.sub(r"\s+", " ", s)
    s = s.translate(str.maketrans("", "", string.punctuation))
    return s.strip()

CATEGORIES = {
    "ACCOUNT_ACCESS": [
        "login", "log in", "sign in", "password", "reset", "otp", "2fa", "two factor",
        "verification", "verify", "blocked", "access", "unlock", "cannot login", "cant login",
        "account locked", "account lock", "cannot sign in", "cant sign in"
    ],
    "BILLING_PAYMENTS": [
        "billing", "invoice", "payment", "charged", "refund", "pricing", "price", "plan",
        "subscription", "credit", "debit", "receipt", "renewal", "upgrade", "downgrade"
    ],
    "TECHNICAL_API": [
        "api", "integration", "integrate", "webhook", "endpoint", "sdk", "token",
        "rate limit", "error code", "bug", "crash", "server", "latency", "timeout",
        "deploy", "environment", "key", "auth"
    ],
    "GENERAL_QUERY": [
        "general", "query", "question", "info", "information", "how to", "guide", "help"
    ],
}

ROUTING = {
    "ACCOUNT_ACCESS": "Support - Account",
    "BILLING_PAYMENTS": "Support - Billing",
    "TECHNICAL_API": "Support - Tech",
    "GENERAL_QUERY": "Support - General",
}

URGENCY_KEYWORDS = {
    "HIGH": ["urgent", "immediate", "asap", "blocked", "cannot", "cant", "down", "critical", "emergency", "today", "deadline", "stuck"],
    "MEDIUM": ["soon", "quick", "priority", "not working", "issue", "problem", "delay"],
}

def compute_urgency(text: str) -> str:
    t = text.lower()
    score = 0
    for kw in URGENCY_KEYWORDS["HIGH"]:
        if kw in t:
            score += 2
    for kw in URGENCY_KEYWORDS["MEDIUM"]:
        if kw in t:
            score += 1
    if score >= 3:
        return "HIGH"
    elif score >= 1:
        return "MEDIUM"
    else:
        return "LOW"

def categorize_email(text: str) -> str:
    t = text.lower()
    hits = []
    for cat, kws in CATEGORIES.items():
        for kw in kws:
            if kw in t:
                hits.append(cat)
                break
    order = ["ACCOUNT_ACCESS", "BILLING_PAYMENTS", "TECHNICAL_API", "GENERAL_QUERY"]
    for o in order:
        if o in hits:
            return o
    return "GENERAL_QUERY"

def auto_reply(category: str) -> str:
    if category == "ACCOUNT_ACCESS":
        return ("Hi there,\n\n"
                "Thanks for reaching out. For account access issues, please try:\n"
                "1) Password reset via the 'Forgot Password' link\n"
                "2) Check spam for the reset/verification email\n"
                "3) If 2FA is enabled, ensure the OTP time is in sync\n\n"
                "If you're still blocked, reply with your registered email and last successful login time. "
                "We'll verify and unlock your account.\n\nRegards,\nSupport Team")
    if category == "BILLING_PAYMENTS":
        return ("Hello,\n\n"
                "We’ve received your billing query. Please share the invoice ID/last 4 digits of the transaction and date. "
                "Meanwhile, you can view invoices and plan details in Billing > Invoices.\n\n"
                "If you were overcharged, we’ll process a refund as per policy in 3–5 business days.\n\nBest,\nBilling Support")
    if category == "TECHNICAL_API":
        return ("Hi,\n\n"
                "Thanks for the technical details. Please provide the request ID, endpoint, and timestamp (UTC). "
                "You can also try regenerating the API key and checking the status page for incidents. "
                "We’ll investigate and get back with RCA.\n\nCheers,\nTech Support")
    return ("Hi,\n\nThanks for contacting us. We’ve logged your query and will revert with details. "
            "If you can share any screenshots or steps to reproduce, that will help us resolve it faster.\n\nRegards,\nSupport")

if __name__ == "__main__":
    in_path = "./Sample_Support_Emails_Dataset.csv"
    df = pd.read_csv(in_path)
    df["text"] = (df["subject"].fillna("") + " " + df["body"].fillna("")).apply(normalize_text)
    df["category"] = df["text"].apply(categorize_email)
    df["urgency"] = df["text"].apply(compute_urgency)
    df["department"] = df["category"].map(ROUTING)
    df["auto_reply"] = df["category"].apply(auto_reply)

    out = df[["sender", "subject", "body", "sent_date", "category", "urgency", "department", "auto_reply"]]
    out.to_csv("Predictions.csv", index=False)

    # Chart
    cat_counts = out["category"].value_counts().sort_index()
    plt.figure()
    cat_counts.plot(kind="bar", title="Email Category Distribution")
    plt.xlabel("Category")
    plt.ylabel("Count")
    plt.tight_layout()
    plt.savefig("category_distribution.png")
    plt.close()

    # Brief report
    with open("Brief_Report.txt", "w", encoding="utf-8") as f:
        f.write("Support Emails Auto-Triage - Baseline Report\n")
        f.write(f"Total emails: {len(out)}\n\n")
        for cat, cnt in cat_counts.items():
            f.write(f"{cat}: {cnt}\n")
        f.write("\nOutputs: Predictions.csv, category_distribution.png\n")