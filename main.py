
"""
Persian-English Auto Translator
Project by Zohreh Shirvalian.

Main entry point for the Markdown-aware translation pipeline.
"""

import argparse
import time
from pathlib import Path

from translator import PersianEnglishTranslator
from markdown_utils import translate_markdown
from translation_cache import TranslationCache


def main():
    parser = argparse.ArgumentParser(
        description="Translate Persian documents into English."
    )

    parser.add_argument(
        "input",
        help="Path to the Persian input file"
    )

    parser.add_argument(
        "output",
        help="Path to the English output file"
    )

    parser.add_argument(
        "--cache",
        default=".cache/translations.json",
        help="Path to the translation cache"
    )

    parser.add_argument(
        "--no-cache",
        action="store_true",
        help="Disable translation caching"
    )

    args = parser.parse_args()

    source_path = Path(args.input)
    output_path = Path(args.output)

    if not source_path.is_file():
        parser.error(f"Input file not found: {source_path}")

    if source_path.resolve() == output_path.resolve():
        parser.error("Input and output must be different files.")

    source = source_path.read_text(encoding="utf-8")

    start_time = time.perf_counter()

    translator = None
    cache = None if args.no_cache else TranslationCache(args.cache)

    stats = {
        "translated": 0,
        "cache_hits": 0
    }

    def run_translation(text):
        nonlocal translator

        if translator is None:
            print("Loading NLLB translation model...", flush=True)
            translator = PersianEnglishTranslator()
            print(f"Device: {translator.device}", flush=True)

        stats["translated"] += 1

        print(
            f"Translating segment {stats['translated']}...",
            flush=True
        )

        return translator.translate(text)

    def cached_translation(text):
        if cache is None:
            return run_translation(text)

        cached = cache.get(text)

        if cached is not None:
            stats["cache_hits"] += 1
            return cached

        return cache.translate(text, run_translation)

    print("Starting translation pipeline...", flush=True)

    result = translate_markdown(
        source,
        cached_translation
    )

    output_path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    output_path.write_text(
        result,
        encoding="utf-8"
    )

    elapsed = time.perf_counter() - start_time

    print("\nTranslation completed successfully.")
    print(f"Output: {output_path}")
    print(f"Translated segments: {stats['translated']}")
    print(f"Cache hits: {stats['cache_hits']}")
    print(f"Execution time: {elapsed:.2f} seconds")


if __name__ == "__main__":
    main()
