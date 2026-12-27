"""
Persian-English Auto Translator
Project by Zohreh Shirvalian

A local Persian-to-English translation tool powered by
Meta's pretrained NLLB-200 model.
"""

import argparse
from pathlib import Path

import torch
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM


MODEL_NAME = "facebook/nllb-200-distilled-600M"


class PersianEnglishTranslator:

    def __init__(self):
        self.device = "cuda" if torch.cuda.is_available() else "cpu"

        self.tokenizer = AutoTokenizer.from_pretrained(
            MODEL_NAME,
            src_lang="pes_Arab"
        )

        self.model = AutoModelForSeq2SeqLM.from_pretrained(
            MODEL_NAME
        ).to(self.device)

        self.model.eval()

    def split_text(self, text, max_tokens=200):
        tokens = self.tokenizer.encode(
            text,
            add_special_tokens=False
        )

        return [
            self.tokenizer.decode(
                tokens[i:i + max_tokens],
                skip_special_tokens=True
            )
            for i in range(0, len(tokens), max_tokens)
        ]

    def translate(self, text):
        if not text.strip():
            return text

        results = []

        for chunk in self.split_text(text):
            inputs = self.tokenizer(
                chunk,
                return_tensors="pt"
            ).to(self.device)

            with torch.inference_mode():
                output = self.model.generate(
                    **inputs,
                    forced_bos_token_id=(
                        self.tokenizer.convert_tokens_to_ids("eng_Latn")
                    ),
                    max_new_tokens=512,
                    num_beams=4
                )

            translated = self.tokenizer.decode(
                output[0],
                skip_special_tokens=True
            )

            results.append(translated)

        return " ".join(results)

    def translate_document(self, text):
        paragraphs = text.split("\n\n")

        return "\n\n".join(
            self.translate(paragraph)
            for paragraph in paragraphs
        )


def main():
    parser = argparse.ArgumentParser(
        description="Translate Persian text into English."
    )

    parser.add_argument("input", help="Input UTF-8 text file")
    parser.add_argument("output", help="Output UTF-8 text file")

    args = parser.parse_args()

    source = Path(args.input).read_text(encoding="utf-8")

    translator = PersianEnglishTranslator()
    result = translator.translate_document(source)

    Path(args.output).write_text(
        result,
        encoding="utf-8"
    )

    print(f"Translation saved to: {args.output}")


if __name__ == "__main__":
    main()
