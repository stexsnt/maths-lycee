#!/usr/bin/env python3
"""
Vérificateur autonome de séquence pédagogique (Mathématiques Lycée).
Destiné à l'agent @verifier dans Antigravity Remote Agents.

Exécute en une commande :
  1. Contrôle syntaxique Python (sans créer __pycache__) + tests pytest.
  2. Garde-fous statiques LaTeX + double passe LuaLaTeX isolée dans /tmp.
  3. Contrôles DOM, responsive sans bandes noires, SVG et KaTeX sur web/*.html.
  4. Contrôle d'hygiène Git (absence d'artefacts temporaires dans le dossier cible).

Usage :
  python3 scripts/check_sequence.py <dossier_chapitre>
  python3 scripts/check_sequence.py premiere_spe/04_derivation --max-overfull 15
"""

from __future__ import annotations

import argparse
import os
import re
import shutil
import subprocess
import sys
import tempfile
from dataclasses import dataclass, field
from pathlib import Path


# ==============================================================================
# Structures de résultat
# ==============================================================================

@dataclass
class SectionReport:
    name: str
    status: str = "OK"  # OK | WARN | FAIL | SKIP
    details: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)
    errors: list[str] = field(default_factory=list)

    def add_error(self, msg: str) -> None:
        self.errors.append(msg)
        self.status = "FAIL"

    def add_warning(self, msg: str) -> None:
        self.warnings.append(msg)
        if self.status == "OK":
            self.status = "WARN"


# ==============================================================================
# 1. Contrôle Python (syntaxe + pytest sans pollution __pycache__ / .pytest_cache)
# ==============================================================================

def check_python(target_dir: Path, tmp_root: Path) -> SectionReport:
    report = SectionReport("Python (syntaxe & pytest)")
    scripts_dir = target_dir / "scripts"
    if not scripts_dir.is_dir():
        report.status = "SKIP"
        report.details.append("Aucun dossier scripts/ détecté.")
        return report

    py_files = sorted(scripts_dir.glob("*.py"))
    if not py_files:
        report.status = "SKIP"
        report.details.append("Aucun fichier .py dans scripts/.")
        return report

    # Vérification syntaxique en mémoire (évite toute création de __pycache__)
    for py_file in py_files:
        try:
            source = py_file.read_text(encoding="utf-8")
            compile(source, str(py_file), "exec")
            report.details.append(f"Syntaxe OK : {py_file.relative_to(target_dir)}")
        except SyntaxError as exc:
            report.add_error(
                f"{py_file.relative_to(target_dir)}:{exc.lineno} : erreur de syntaxe ({exc.msg})"
            )

    # Exécution de pytest sur les fichiers de test
    test_files = sorted(scripts_dir.glob("test_*.py"))
    if not test_files:
        report.add_warning("Aucun fichier test_*.py trouvé dans scripts/.")
        return report

    env = os.environ.copy()
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    cache_dir = tmp_root / "pytest_cache"

    cmd = [
        sys.executable,
        "-B",
        "-m",
        "pytest",
        "-v",
        "--tb=short",
        "-o",
        f"cache_dir={cache_dir}",
        *[str(f) for f in test_files],
    ]
    proc = subprocess.run(
        cmd,
        cwd=target_dir,
        env=env,
        capture_output=True,
        text=True,
    )
    if proc.returncode == 0:
        summary_line = next(
            (line.strip() for line in reversed(proc.stdout.splitlines()) if line.strip()),
            "Tests passés",
        )
        report.details.append(f"pytest OK : {summary_line}")
    else:
        output = (proc.stdout + "\n" + proc.stderr).strip()
        tail = "\n".join(output.splitlines()[-25:])
        report.add_error(f"Échec pytest (code {proc.returncode}) :\n{tail}")

    return report


# ==============================================================================
# 2. Contrôle LuaLaTeX (garde-fous statiques + compilation 2 passes en /tmp)
# ==============================================================================

def _strip_tex_comments(content: str) -> list[tuple[int, str]]:
    """Retourne les couples (numéro_de_ligne, texte_sans_commentaire)."""
    cleaned: list[tuple[int, str]] = []
    for lineno, line in enumerate(content.splitlines(), 1):
        no_comment = re.sub(r"(?<!\\)((?:\\\\)*)%.*", r"\1", line)
        cleaned.append((lineno, no_comment))
    return cleaned


def _static_tex_checks(tex_file: Path, target_dir: Path, report: SectionReport) -> None:
    rel = tex_file.relative_to(target_dir)
    lines = _strip_tex_comments(tex_file.read_text(encoding="utf-8"))

    forbidden_rules = [
        (
            re.compile(r"\\usepackage(?:\[[^\]]*\])?\{[^}]*\b(amssymb|amsfonts)\b[^}]*\}"),
            "Package interdit (conflit unicode-math) : amssymb/amsfonts détecté",
        ),
        (
            re.compile(r"\\usepackage(?:\[[^\]]*\])?\{[^}]*\b(inputenc|fontenc|lmodern)\b[^}]*\}"),
            "Package legacy interdit sous LuaLaTeX (inputenc/fontenc/lmodern)",
        ),
        (
            re.compile(r"\\titrepellule\b"),
            "Macro obsolète \\titrepellule détectée (utiliser boitecours)",
        ),
        (
            re.compile(r"\\begin\{lstlistings\}"),
            "Faute d'environnement : utiliser lstlisting (au singulier)",
        ),
    ]

    for lineno, text in lines:
        for pattern, message in forbidden_rules:
            if pattern.search(text):
                report.add_error(f"{rel}:{lineno} : {message}")


def check_latex(target_dir: Path, tmp_root: Path, max_overfull: float) -> SectionReport:
    report = SectionReport("LuaLaTeX (statique & compilation)")
    tex_files = sorted(
        f for f in target_dir.glob("*.tex") if f.name != "preambule.tex"
    )
    if not tex_files:
        report.status = "SKIP"
        report.details.append("Aucun fichier .tex compilable dans le dossier cible.")
        return report

    # Garde-fous statiques
    for tex_file in tex_files:
        _static_tex_checks(tex_file, target_dir, report)

    lualatex_bin = shutil.which("lualatex")
    if not lualatex_bin:
        report.add_error("Binaire 'lualatex' introuvable dans le PATH (exécuter setup.sh).")
        return report

    build_dir = tmp_root / "texbuild"
    build_dir.mkdir(parents=True, exist_ok=True)

    for tex_file in tex_files:
        rel = tex_file.relative_to(target_dir)
        compile_ok = True
        for pass_idx in (1, 2):
            cmd = [
                lualatex_bin,
                "-interaction=nonstopmode",
                "-halt-on-error",
                f"-output-directory={build_dir}",
                tex_file.name,
            ]
            proc = subprocess.run(
                cmd,
                cwd=target_dir,
                capture_output=True,
                text=True,
                errors="replace",
            )
            if proc.returncode != 0:
                compile_ok = False
                err_lines = [
                    ln for ln in proc.stdout.splitlines()
                    if ln.startswith("!") or "Undefined control sequence" in ln or "l." in ln[:4]
                ]
                excerpt = "\n".join(err_lines[:12]) or "\n".join(proc.stdout.splitlines()[-15:])
                report.add_error(f"{rel} (passe {pass_idx}) : échec lualatex :\n{excerpt}")
                break

        if not compile_ok:
            continue

        log_path = build_dir / f"{tex_file.stem}.log"
        if log_path.exists():
            log_text = log_path.read_text(encoding="utf-8", errors="replace")

            if "Undefined control sequence" in log_text:
                report.add_error(f"{rel} : 'Undefined control sequence' présent dans le log.")

            # Analyse des Overfull \hbox
            overfulls = [
                float(val)
                for val in re.findall(r"Overfull \\hbox \(([0-9.]+)pt too wide\)", log_text)
            ]
            blocking = [v for v in overfulls if v > max_overfull]
            minor = [v for v in overfulls if 2.0 < v <= max_overfull]

            if blocking:
                report.add_error(
                    f"{rel} : {len(blocking)} Overfull \\hbox > {max_overfull:.0f}pt "
                    f"(max {max(blocking):.1f}pt)"
                )
            elif minor:
                report.add_warning(
                    f"{rel} : {len(minor)} Overfull \\hbox mineur(s) (max {max(minor):.1f}pt)"
                )

            if re.search(r"LaTeX Warning: Reference .* undefined", log_text):
                report.add_warning(f"{rel} : référence LaTeX indéfinie après 2 passes.")

        report.details.append(f"Compilation OK (2 passes) : {rel}")

    return report


# ==============================================================================
# 3. Contrôle HTML / DOM / SVG / KaTeX (web/*.html)
# ==============================================================================

def check_html(target_dir: Path) -> SectionReport:
    report = SectionReport("HTML / DOM / KaTeX (web/*.html)")
    web_dir = target_dir / "web"
    html_files = sorted(web_dir.glob("*.html")) if web_dir.is_dir() else []

    if not html_files:
        report.status = "SKIP"
        report.details.append("Aucun fichier HTML dans web/.")
        return report

    try:
        import lxml.html  # type: ignore
    except ImportError:
        report.add_error("Module 'lxml' introuvable (installer python3-lxml via setup.sh).")
        return report

    for path in html_files:
        rel = path.relative_to(target_dir)
        raw = path.read_text(encoding="utf-8")

        try:
            doc = lxml.html.fromstring(raw)
        except Exception as exc:
            report.add_error(f"{rel} : erreur de parsing HTML ({exc})")
            continue

        slides = doc.xpath(
            '//section[contains(concat(" ", normalize-space(@class), " "), " deck-slide ")]'
        )
        svgs = doc.xpath("//svg")

        is_deck = "diaporama" in path.name.lower() or len(slides) > 0
        if is_deck:
            if not slides:
                report.add_error(f"{rel} : aucune <section class='deck-slide'> détectée.")
            for idx, slide in enumerate(slides, 1):
                section_classes = slide.get("class", "").split()
                if not any(c.startswith("theme-") for c in section_classes):
                    report.add_error(
                        f"{rel} : diapo {idx} sans classe theme-* sur .deck-slide (risque bandes noires)"
                    )
                inner_slides = slide.xpath(
                    './/*[contains(concat(" ", normalize-space(@class), " "), " slide ")]'
                )
                for inner in inner_slides:
                    inner_classes = inner.get("class", "").split()
                    if not any(c.startswith("theme-") for c in inner_classes):
                        report.add_warning(
                            f"{rel} : diapo {idx} sans classe theme-* dupliquée sur .slide"
                        )
            if not svgs:
                report.add_error(f"{rel} : aucune figure vectorielle <svg> détectée.")
            if "@media print" not in raw:
                report.add_warning(f"{rel} : aucune règle @media print détectée.")

        # Suppression de <script> et <style> avant contrôle KaTeX et placeholders
        clean = re.sub(r"<(script|style)\b[^>]*>.*?</\1>", "", raw, flags=re.S | re.I)

        open_in, close_in = clean.count(r"\("), clean.count(r"\)")
        open_disp, close_disp = clean.count(r"\["), clean.count(r"\]")

        if open_in != close_in:
            report.add_error(f"{rel} : déséquilibre \\( ({open_in}) vs \\) ({close_in})")
        if open_disp != close_disp:
            report.add_error(f"{rel} : déséquilibre \\[ ({open_disp}) vs \\] ({close_disp})")

        math_blocks = [
            a or b
            for a, b in re.findall(r"\\\((.*?)\\\)|\\\[(.*?)\\\]", clean, flags=re.S)
        ]

        if math_blocks and "katex" not in raw.lower():
            report.add_error(f"{rel} : formules détectées mais KaTeX n'est pas chargé.")

        for idx, expr in enumerate(math_blocks, 1):
            snippet = " ".join(expr.split())[:65]
            if "<" in expr or ">" in expr:
                report.add_error(
                    f"{rel} : formule KaTeX #{idx} contient '<' ou '>' brut (écrire &lt; / &gt;) -> {snippet}"
                )
            if re.search(r"(?:\\[,;:!]|^)\s*[\^_]", expr.strip()):
                report.add_error(
                    f"{rel} : formule KaTeX #{idx} a ^/_ sans base vide {{}} -> {snippet}"
                )

        # Placeholders résiduels
        for match in re.finditer(r"__[A-Z0-9_]{2,}__|\bTODO\b|\{\{[^}]+\}\}", clean):
            report.add_error(f"{rel} : placeholder résiduel '{match.group(0)}'")

        report.details.append(
            f"{rel} : {len(slides)} diapo(s), {len(svgs)} SVG, {len(math_blocks)} formule(s) KaTeX"
        )

    return report


# ==============================================================================
# 4. Contrôle d'hygiène du dossier (zéro artefact temporaire)
# ==============================================================================

ARTIFACT_SUFFIXES = {
    ".aux", ".log", ".out", ".toc", ".fls", ".fdb_latexmk",
    ".synctex.gz", ".nav", ".snm", ".vrb", ".bbl", ".blg",
}
ARTIFACT_DIRS = {"__pycache__", ".pytest_cache"}


def check_hygiene(target_dir: Path) -> SectionReport:
    report = SectionReport("Hygiène Git (artefacts temporaires)")
    found: list[str] = []

    for p in target_dir.rglob("*"):
        rel = str(p.relative_to(target_dir))
        if p.is_dir() and p.name in ARTIFACT_DIRS:
            found.append(f"{rel}/")
        elif p.is_file():
            if any(p.name.endswith(suf) for suf in ARTIFACT_SUFFIXES):
                found.append(rel)

    if found:
        for item in sorted(found):
            report.add_error(f"Artefact à supprimer avant commit : {item}")
    else:
        report.details.append("Aucun fichier auxiliaire LaTeX ou cache Python dans le dossier cible.")

    return report


# ==============================================================================
# Rendu console & Markdown
# ==============================================================================

def format_console(target_dir: Path, reports: list[SectionReport]) -> str:
    lines = [f"=== Vérification de la séquence : {target_dir} ===", ""]
    for rep in reports:
        lines.append(f"[{rep.status}] {rep.name}")
        for d in rep.details:
            lines.append(f"  - {d}")
        for w in rep.warnings:
            lines.append(f"  ! WARN : {w}")
        for e in rep.errors:
            indented = e.replace("\n", "\n      ")
            lines.append(f"  x FAIL : {indented}")
        lines.append("")

    has_fail = any(r.status == "FAIL" for r in reports)
    verdict = "ÉCHEC (corrections requises)" if has_fail else "VALIDÉ"
    lines.append(f"=== Verdict technique global : {verdict} ===")
    return "\n".join(lines)


def format_markdown(target_dir: Path, reports: list[SectionReport]) -> str:
    has_fail = any(r.status == "FAIL" for r in reports)
    verdict = "NON VALIDÉ" if has_fail else "VALIDÉ"
    lines = [
        f"## Contrôles automatisés (`check_sequence.py`) — **{verdict}**",
        "",
        f"Dossier contrôlé : `{target_dir}`",
        "",
        "| Volet | Statut | Synthèse |",
        "|---|---|---|",
    ]
    for rep in reports:
        summary_parts = []
        if rep.errors:
            summary_parts.append(f"{len(rep.errors)} erreur(s)")
        if rep.warnings:
            summary_parts.append(f"{len(rep.warnings)} avertissement(s)")
        if not summary_parts:
            summary_parts.append(rep.details[0] if rep.details else "RAS")
        lines.append(f"| {rep.name} | **{rep.status}** | {'; '.join(summary_parts)} |")

    issues = [
        (rep.name, "ERREUR", msg) for rep in reports for msg in rep.errors
    ] + [
        (rep.name, "AVERTISSEMENT", msg) for rep in reports for msg in rep.warnings
    ]
    if issues:
        lines.append("")
        lines.append("### Points relevés")
        for sec, level, msg in issues:
            one_line = " ".join(msg.split())
            lines.append(f"- **[{level}] {sec}** : {one_line}")

    return "\n".join(lines) + "\n"


# ==============================================================================
# Point d'entrée CLI
# ==============================================================================

def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Vérifie une séquence de mathématiques lycée (Python, LuaLaTeX, HTML/KaTeX, hygiène)."
    )
    parser.add_argument(
        "target",
        nargs="?",
        default=".",
        help="Dossier du chapitre à vérifier (défaut : répertoire courant).",
    )
    parser.add_argument(
        "--max-overfull",
        type=float,
        default=15.0,
        help="Seuil bloquant en points pour Overfull \\hbox (défaut : 15.0).",
    )
    parser.add_argument("--skip-python", action="store_true", help="Ignorer les contrôles Python/pytest.")
    parser.add_argument("--skip-latex", action="store_true", help="Ignorer la compilation LuaLaTeX.")
    parser.add_argument("--skip-html", action="store_true", help="Ignorer les contrôles HTML/KaTeX.")
    parser.add_argument(
        "--markdown",
        action="store_true",
        help="Afficher le rapport au format Markdown (prêt pour 04_rapport_verification.md).",
    )
    return parser.parse_args(argv)


def main(argv: list[str]) -> int:
    args = parse_args(argv)
    target_dir = Path(args.target).resolve()

    if not target_dir.is_dir():
        print(f"Erreur : dossier introuvable : {target_dir}", file=sys.stderr)
        return 2

    reports: list[SectionReport] = []
    with tempfile.TemporaryDirectory(prefix="check_seq_") as tmp_name:
        tmp_root = Path(tmp_name)

        if not args.skip_python:
            reports.append(check_python(target_dir, tmp_root))
        if not args.skip_latex:
            reports.append(check_latex(target_dir, tmp_root, args.max_overfull))
        if not args.skip_html:
            reports.append(check_html(target_dir))
        reports.append(check_hygiene(target_dir))

    if args.markdown:
        print(format_markdown(target_dir, reports))
    else:
        print(format_console(target_dir, reports))

    return 1 if any(r.status == "FAIL" for r in reports) else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
