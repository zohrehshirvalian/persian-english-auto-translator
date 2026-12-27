"""
Markdown preservation utilities.

Translate text while preserving common Markdown formatting.
Project by Zohreh Shirvalian.
"""

import re


INLINE_PATTERN = re.compile(
    r"(`+[^`\n]+`+"
    r"|!?\[[^\]\n]*\]\([^)\n]*\)"
    r"|https?://[^\s<>]+"
    r"|\*\*|__|\*|_|~~)"
)

PREFIX_PATTERN = re.compile(
    r"^(\s*(?:>\s*)*(?:#{1,6}\s+"
    r"|[-+*]\s+|\d+[.)]\s+)?)"
)

PERSIAN_PATTERN = re.compile(r"[\u0600-\u06FF]")


def translate_inline(text, translate_func):
    """Preserve inline formatting, links and code."""

    def translate_text(value):
        if not PERSIAN_PATTERN.search(value):
            return value

        leading = value[:len(value) - len(value.lstrip())]
        trailing = value[len(value.rstrip()):]

        return leading + translate_func(value.strip()) + trailing

    parts = INLINE_PATTERN.split(text)
    result = []

    for index, part in enumerate(parts):
        if index % 2 == 0:
            result.append(translate_text(part))
            continue

        link = re.fullmatch(
            r"(!?)\[([^\]]*)\]\(([^)]*)\)", part
        )

        if link:
            image, label, destination = link.groups()
            label = translate_text(label)
            result.append(
                f"{image}[{label}]({destination})"
            )
        else:
            result.append(part)

    return "".join(result)


def translate_markdown(text, translate_func):
    """Translate common Markdown elements line by line."""

    result = []
    fence = None

    for raw_line in text.splitlines(keepends=True):
        line = raw_line.rstrip("\r\n")
        ending = raw_line[len(line):]

        marker = re.match(r"^\s*(`{3,}|~{3,})", line)

        if fence:
            result.append(raw_line)

            if (
                marker
                and marker.group(1)[0] == fence[0]
                and len(marker.group(1)) >= len(fence)
                and not line[marker.end():].strip()
            ):
                fence = None

            continue

        if marker:
            fence = marker.group(1)
            result.append(raw_line)
            continue

        if (
            not line.strip()
            or re.fullmatch(r"\s*([-*_])(?:\s*\1){2,}\s*", line)
            or line.startswith(("    ", "\t"))
        ):
            result.append(raw_line)
            continue

        prefix = PREFIX_PATTERN.match(line).group(1)
        content = line[len(prefix):]

        translated = translate_inline(
            content, translate_func
        )

        result.append(prefix + translated + ending)

    return "".join(result)
