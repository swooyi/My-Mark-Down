from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
RAW_DIR = ROOT / "output" / "raw-text"
LATEX_DIR = ROOT / "output" / "latex-md"
HWP_DIR = ROOT / "output" / "hwp-md"


PUA_TO_LATEX = {
    "\ue034": "1",
    "\ue035": "2",
    "\ue036": "3",
    "\ue037": "4",
    "\ue038": "5",
    "\ue039": "6",
    "\ue03a": "7",
    "\ue03b": "8",
    "\ue03c": "9",
    "\ue03d": "0",
    "\ue044": "(",
    "\ue045": ")",
    "\ue046": "-",
    "\ue047": "=",
    "\ue048": "+",
    "\ue04b": r"\{",
    "\ue04c": r"\}",
    "\ue052": ",",
    "\ue055": r"\frac{}{}",
    "\ue056": "",
    "\ue05c": r"\sqrt{}",
    "\ue067": r"\sum",
    "\ue06d": r"\frac{}{}",
    "\ue078": r"\begin{cases}",
    "\ue079": r"\begin{cases}",
    "\ue07a": r"\end{cases}",
    "\ue07b": r"\end{cases}",
    "\ue09d": r"\alpha",
    "\ue09e": r"\beta",
    "\ue0a4": r"\pi",
    "\ue0ac": r"\theta",
    "\ue0e5": "a",
    "\ue0e6": "f",
    "\ue0e7": "c",
    "\ue0ea": "y",
    "\ue0eb": "g",
    "\ue0ec": "h",
    "\ue0ed": "i",
    "\ue0ee": "j",
    "\ue0ef": "k",
    "\ue0f1": "m",
    "\ue0f2": "n",
    "\ue0f4": "p",
    "\ue0f6": "r",
    "\ue0f8": "t",
    "\ue0fc": "x",
    "\ue0fd": "y",
    "\ue101": r"\mid",
    "\ue000": r"\emptyset",
    "\ue002": "C",
    "\ue00c": "M",
    "\ue012": "S",
    "\ue017": "X",
}

LATEX_TO_HWP = {
    r"\{": "LEFT{",
    r"\}": "RIGHT}",
    r"\frac{}{}": "{} over {}",
    r"\sqrt{}": "sqrt {}",
    r"\sum": "sum",
    r"\begin{cases}": "{cases{",
    r"\end{cases}": "}",
    r"\alpha": "alpha",
    r"\beta": "beta",
    r"\pi": "pi",
    r"\theta": "theta",
    r"\mid": "|",
    r"\emptyset": "EMPTY",
}


def convert_text(text: str, mapping: dict[str, str]) -> str:
    return "".join(mapping.get(ch, ch) for ch in text)


def mark_math_lines(text: str) -> str:
    lines = []
    for line in text.splitlines():
        stripped = line.strip()
        if not stripped:
            lines.append("")
            continue
        has_math = any(token in line for token in ("\\", "=", "+", "->", "<", ">", "lim", "log", "sin", "cos", "tan"))
        if has_math and not stripped.startswith("#"):
            lines.append(line)
        else:
            lines.append(line)
    return "\n".join(lines).rstrip() + "\n"


def build_one(raw_name: str, latex_name: str, hwp_name: str, title: str) -> None:
    raw_text = (RAW_DIR / raw_name).read_text(encoding="utf-8")
    latex_text = convert_text(raw_text, PUA_TO_LATEX)
    latex_text = mark_math_lines(latex_text)

    hwp_text = latex_text
    for src, dst in LATEX_TO_HWP.items():
        hwp_text = hwp_text.replace(src, dst)

    header = (
        f"# {title}\n\n"
        "> PDF 텍스트 추출 기반 초안입니다. 원본 PDF의 수식 전용 글리프를 규칙 기반으로 변환했습니다.\n"
        "> 분수처럼 상하 배치 정보가 필요한 수식은 원본 페이지 이미지와 대조 검수가 필요합니다.\n\n"
    )
    LATEX_DIR.mkdir(parents=True, exist_ok=True)
    HWP_DIR.mkdir(parents=True, exist_ok=True)
    (LATEX_DIR / latex_name).write_text(header + latex_text, encoding="utf-8", newline="\n")
    (HWP_DIR / hwp_name).write_text(header + hwp_text, encoding="utf-8", newline="\n")


def main() -> None:
    build_one(
        "math_questions_raw.txt",
        "2025-09-go2-math-questions-latex.md",
        "2025-09-go2-math-questions-hwp.md",
        "2025학년도 9월 고2 전국연합학력평가 수학 문제",
    )
    build_one(
        "math_solutions_raw.txt",
        "2025-09-go2-math-solutions-latex.md",
        "2025-09-go2-math-solutions-hwp.md",
        "2025학년도 9월 고2 전국연합학력평가 수학 해설",
    )


if __name__ == "__main__":
    main()
