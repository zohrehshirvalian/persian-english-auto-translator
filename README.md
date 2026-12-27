
# Persian-English Auto Translator

![Python](https://img.shields.io/badge/Python-3.11-3776AB?logo=python&logoColor=white)
![PyTorch](https://img.shields.io/badge/PyTorch-Deep%20Learning-EE4C2C?logo=pytorch)
![Hugging Face](https://img.shields.io/badge/Hugging%20Face-NLLB-FFD21E)
![Tests](https://github.com/zohrehshirvalian/persian-english-auto-translator/actions/workflows/test.yml/badge.svg)
![Version](https://img.shields.io/badge/Version-0.1.0-754EC6)

An AI-powered Persian-to-English translation pipeline designed
for automated bilingual content publishing, Markdown processing,
and efficient local machine translation without paid translation APIs.

Developed by **Zohreh Shirvalian** with AI-assisted development.

## Project Overview

This project was inspired by a real-world challenge:
automating the publication of Persian research articles and
editorial content in English while preserving document structure.

The translation pipeline integrates Meta's pretrained
NLLB-200 model with Python-based document processing,
persistent caching, and automated testing.

## Key Features

- Persian-to-English neural machine translation
- Local inference without paid translation APIs
- Common Markdown formatting preservation
- Persistent translation caching using SHA-256
- Automatic CPU and CUDA device selection
- Lazy model loading
- Long-text segmentation
- Command-line interface
- Translation progress logging
- Execution time reporting
- Automated GitHub Actions smoke tests

## System Architecture

```mermaid
flowchart TD
    A[Persian Markdown Document] --> B[CLI Interface]
    B --> C[Markdown Processor]
    C --> D{Translation Cache}
    D -->|Cache Hit| E[Cached Translation]
    D -->|Cache Miss| F[NLLB-200 Model]
    F --> G[Save Translation]
    G --> H[Document Reconstruction]
    E --> H
    H --> I[English Markdown Document]
```

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application development |
| PyTorch | Neural network inference |
| Hugging Face Transformers | Model integration |
| NLLB-200 | Neural machine translation |
| SentencePiece | Tokenization |
| SHA-256 | Cache key generation |
| JSON | Persistent cache storage |
| Markdown | Structured document processing |
| GitHub Actions | Continuous integration and testing |

## Project Structure

```text
persian-english-auto-translator/
├── .github/
│   └── workflows/
│       └── test.yml
├── main.py
├── translator.py
├── markdown_utils.py
├── translation_cache.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation

Clone the repository:

```bash
git clone https://github.com/zohrehshirvalian/persian-english-auto-translator.git
cd persian-english-auto-translator
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

Python 3.11 is recommended.

The pretrained model is downloaded automatically
when translation is first required.

## Usage

Translate a Persian Markdown document:

```bash
python main.py article-fa.md article-en.md
```

Disable translation caching:

```bash
python main.py article-fa.md article-en.md --no-cache
```

Use a custom cache location:

```bash
python main.py article-fa.md article-en.md --cache translations.json
```

## Translation Example

Illustrative Persian input:

```markdown
# سلام دنیا

این یک متن آزمایشی است.
```

Illustrative English output:

```markdown
# Hello World

This is a test text.
```

## Automated Testing

GitHub Actions automatically runs initial integration tests:

- Python syntax validation
- Dependency installation
- Real model inference
- Translation output validation
- Basic Markdown heading preservation
- Repeated translation output consistency
- Test artifact generation

## Real-World Application

This project originated from the bilingual publishing
workflow of my personal website.

The website combines content management, Python automation,
machine translation, and automated deployment to support
Persian and English content publishing.

Website: https://zohrehshirvalian.ir

## Limitations

- Machine-generated translations require human review.
- Translation speed depends on hardware and document length.
- Complex Markdown structures may require additional processing.
- The initial model download requires internet access.
- The current tests do not measure semantic translation quality.
- The pretrained NLLB model is intended for research use
  and is subject to its own licensing restrictions.

## Model Attribution

This project integrates the pretrained model:

[facebook/nllb-200-distilled-600M](https://huggingface.co/facebook/nllb-200-distilled-600M)

The underlying neural translation model was developed by Meta.
This project focuses on model integration, document processing,
caching, automation, and publishing workflows.

## Roadmap

- [x] Core translation engine
- [x] Markdown processing
- [x] Persistent translation cache
- [x] Command-line interface
- [x] Automated smoke testing
- [ ] Extended unit tests
- [ ] Batch document translation
- [ ] Translation quality evaluation
- [ ] Graphical user interface

## Author

**Zohreh Shirvalian**

Political Science Researcher | Content & SEO Specialist

Interests: AI automation, digital publishing,
computational research, and content technology.

- Website: https://zohrehshirvalian.ir
- GitHub: https://github.com/zohrehshirvalian

## License

No license has been assigned to the project code yet.
The pretrained model is subject to its separate license.
