"""
Persistent translation cache.
Project by Zohreh Shirvalian.

Stores previous translations to reduce repeated inference.
"""

import hashlib
import json
from pathlib import Path


class TranslationCache:

    def __init__(
        self,
        cache_file=".cache/translations.json",
        namespace="nllb-600m-pes-eng-v1"
    ):
        self.path = Path(cache_file)
        self.namespace = namespace
        self.data = self.load()

    def load(self):
        if not self.path.exists():
            return {}

        try:
            data = json.loads(
                self.path.read_text(encoding="utf-8")
            )
            return data if isinstance(data, dict) else {}
        except (OSError, ValueError):
            return {}

    def generate_key(self, text):
        value = f"{self.namespace}\0{text}"

        return hashlib.sha256(
            value.encode("utf-8")
        ).hexdigest()

    def get(self, text):
        return self.data.get(
            self.generate_key(text)
        )

    def set(self, text, translation):
        self.data[
            self.generate_key(text)
        ] = translation

        self.save()

    def save(self):
        self.path.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        temporary = self.path.with_suffix(".tmp")

        temporary.write_text(
            json.dumps(
                self.data,
                ensure_ascii=False,
                indent=2
            ),
            encoding="utf-8"
        )

        temporary.replace(self.path)

    def translate(self, text, translate_func):
        cached = self.get(text)

        if cached is not None:
            return cached

        translation = translate_func(text)

        self.set(text, translation)

        return translation
