class SaasController:
    def process(self, action: str, text: str) -> str:
        if action == "uppercase":
            return text.upper()
        elif action == "reverse":
            return text[::-1]
        elif action == "word_count":
            return str(len(text.split()))
        else:
            return "Unknown action"