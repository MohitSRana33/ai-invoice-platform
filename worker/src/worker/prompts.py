class Prompts:
    def extraction_prompt(invoice_text: str) -> str:
        return (
            "Extract the invoice fields from the text below.\n"
            "Rules: use ISO dates (YYYY-MM-DD); write amounts as plain numbers "
            "without commas or currency symbols; if a field is missing, leave it out.\n\n"
            f"INVOICE:\n{invoice_text}"
        )