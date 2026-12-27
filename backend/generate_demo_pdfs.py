from pathlib import Path

import fitz


DOCUMENTS = {
    "sample_1.pdf": [
        "FIXED DEPOSIT POLICY",
        "Minimum FD Deposit: INR 1,000.",
        "Tenure: 7 days to 10 years.",
        "Interest is paid at maturity or monthly, depending on the selected payout option.",
        "Premature withdrawal may incur a penalty of 1 percent below the applicable rate.",
        "Loan against FD is available up to 90 percent of the deposit value.",
    ],
    "sample_2.pdf": [
        "UPI AND PAYMENTS POLICY",
        "UPI daily transaction limit: INR 1 lakh, subject to bank and NPCI limits.",
        "UPI transaction limit: 20 transactions per day.",
        "UPI auto-reversal generally completes within 5 working days.",
        "Failed IMPS transfers are reversed within 2 working hours.",
        "Cardless ATM withdrawal is available for transactions up to INR 10,000 per day.",
    ],
    "sample_3.pdf": [
        "CREDIT CARD POLICY",
        "Neo credit card cashback: 5 percent on partner categories and 1 percent on other eligible purchases.",
        "Credit card billing cycle: 30 days.",
        "Minimum due: 5 percent of the outstanding amount or INR 500, whichever is higher.",
        "Interest-free period: up to 50 days when the full statement balance is paid by the due date.",
        "Late payment fee: INR 500 for balances above INR 10,000.",
    ],
    "sample_4.pdf": [
        "SAVINGS ACCOUNT POLICY",
        "Minimum average monthly balance: INR 5,000 for urban accounts.",
        "Cash withdrawal limit: INR 50,000 per day through debit card.",
        "NEFT and RTGS transfers do not have an account opening fee.",
        "Dormant account activation requires identity and address verification.",
        "Nomination is available for every savings account.",
    ],
    "sample_5.pdf": [
        "PERSONAL LOAN POLICY",
        "Personal loan foreclosure charge: 2 percent of the outstanding principal after 6 EMIs.",
        "Minimum personal loan amount: Rs. 25,000.",
        "Maximum personal loan amount: Rs. 20 lakh.",
        "Processing fee: up to 2 percent of the sanctioned amount plus applicable taxes.",
        "Prepayment after 12 EMIs has no foreclosure charge.",
    ],
    "sample_6.pdf": [
        "KYC AND SECURITY POLICY",
        "PAN and Aadhaar are required for KYC for applicable account types.",
        "Address proof must be dated within the last 3 months.",
        "Never share your OTP, PIN, CVV, or password with anyone.",
        "FinBase will never ask customers to reveal an OTP during a call or message.",
        "Report suspected fraud immediately through the official FinBase helpline.",
    ],
}


def generate_documents(output_directory: Path) -> None:
    output_directory.mkdir(parents=True, exist_ok=True)
    for filename, lines in DOCUMENTS.items():
        pdf = fitz.open()
        page = pdf.new_page(width=595, height=842)
        y = 60
        for index, line in enumerate(lines):
            color = (0.1, 0.25, 0.4) if index == 0 else (0.1, 0.1, 0.1)
            page.insert_text(
                (50, y),
                line,
                fontsize=16 if index == 0 else 11,
                fontname="helv",
                color=color,
            )
            y += 42 if index == 0 else 34
        pdf.save(output_directory / filename)
        pdf.close()


if __name__ == "__main__":
    generate_documents(Path(__file__).resolve().parent / "data")
