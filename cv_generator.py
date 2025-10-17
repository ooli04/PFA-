import re
from datetime import date
from typing import Tuple


def extract_keywords(text: str) -> set:
    text_lower = text.lower()
    tokens = re.findall(r"[a-zA-ZÀ-ÿ0-9+#\.\-]{3,}", text_lower)
    stopwords = {
        "des","les","dans","pour","avec","sur","par","que","qui","est","sont","une","un","et","ou",
        "de","du","la","le","au","aux","d","l","à","en","ce","cet","cette","ces","vos","nos",
        "son","sa","ses","leur","leurs","plus","moins","très","ainsi","poste","offre","mission",
        "profil","expérience","experience","ans","année","années","stage","contrat","nous","vous","notre",
    }
    return {t for t in tokens if t not in stopwords}


def parse_lines_or_csv(text: str) -> list:
    if "," in text and "\n" not in text.strip():
        items = [p.strip() for p in text.split(",")]
    else:
        items = [p.strip() for p in text.splitlines()]
    return [i for i in items if i]


def score_phrase_against_keywords(phrase: str, keywords: set) -> int:
    phrase_tokens = set(extract_keywords(phrase))
    return len(phrase_tokens & keywords)


def tailor_skills(skills_text: str, job_keywords: set) -> list:
    skills = parse_lines_or_csv(skills_text)
    scored = [(skill, score_phrase_against_keywords(skill, job_keywords)) for skill in skills]
    scored.sort(key=lambda x: (-x[1], skills.index(x[0])))
    return [s for s, _ in scored]


def generate_summary(full_name: str, target_title: str, top_skills: list) -> str:
    highlighted = ", ".join(top_skills[:4]) if top_skills else "compétences pertinentes"
    title_part = (" pour un poste de " + target_title.strip()) if target_title.strip() else ""
    return f"Professionnel(le){title_part}, mettant en avant: {highlighted}."


def compose_cv(
    full_name: str,
    email: str,
    phone: str,
    location: str,
    target_title: str,
    job_desc: str,
    skills_sorted: list,
    experience_text: str,
    education_text: str,
    certs_text: str,
    languages_text: str,
    links_text: str,
):
    today = date.today().strftime("%d/%m/%Y")
    summary = generate_summary(full_name, target_title, skills_sorted)

    def section(title: str, body_lines: list) -> str:
        if not body_lines:
            return ""
        return f"\n{title}\n" + "\n".join(f"- {line}" for line in body_lines) + "\n"

    exp_lines = [l for l in experience_text.splitlines() if l.strip()]
    edu_lines = parse_lines_or_csv(education_text)
    cert_lines = parse_lines_or_csv(certs_text)
    lang_lines = parse_lines_or_csv(languages_text)
    link_lines = parse_lines_or_csv(links_text)

    # Text version
    text_parts = [
        full_name.strip() or "",
        f"Email: {email.strip()} | Tél: {phone.strip()} | {location.strip()}",
        "",
        f"Objectif: {target_title.strip()}" if target_title.strip() else "",
        f"Résumé: {summary}",
        section("Compétences clés", skills_sorted),
        section("Expériences", exp_lines),
        section("Formation", edu_lines),
        section("Certifications", cert_lines),
        section("Langues", lang_lines),
        section("Liens", link_lines),
        f"\nGénéré le {today}",
    ]
    text_content = "\n".join([p for p in text_parts if p is not None])

    # HTML version
    def html_list(items: list) -> str:
        if not items:
            return ""
        return "<ul>" + "".join(f"<li>{tk_html_escape(i)}</li>" for i in items) + "</ul>"

    html = f"""
<!DOCTYPE html>
<html lang=\"fr\">
<head>
  <meta charset=\"utf-8\" />
  <title>CV - {tk_html_escape(full_name)}</title>
  <style>
    body {{ font-family: Arial, sans-serif; line-height: 1.4; color: #222; margin: 32px; }}
    header {{ border-bottom: 2px solid #444; margin-bottom: 16px; }}
    h1 {{ margin: 0; }}
    h2 {{ margin-top: 24px; border-bottom: 1px solid #ddd; padding-bottom: 4px; }}
    .contact {{ color: #555; margin-top: 4px; }}
    .section {{ margin-top: 16px; }}
  </style>
</head>
<body>
  <header>
    <h1>{tk_html_escape(full_name)}</h1>
    <div class=\"contact\">Email: {tk_html_escape(email)} | Tél: {tk_html_escape(phone)} | {tk_html_escape(location)}</div>
  </header>
  {f'<p><strong>Objectif:</strong> {tk_html_escape(target_title)}</p>' if target_title.strip() else ''}
  <p><strong>Résumé:</strong> {tk_html_escape(summary)}</p>

  <div class=\"section\">
    <h2>Compétences clés</h2>
    {html_list(skills_sorted)}
  </div>

  <div class=\"section\">
    <h2>Expériences</h2>
    {html_list(exp_lines)}
  </div>

  <div class=\"section\">
    <h2>Formation</h2>
    {html_list(edu_lines)}
  </div>

  <div class=\"section\">
    <h2>Certifications</h2>
    {html_list(cert_lines)}
  </div>

  <div class=\"section\">
    <h2>Langues</h2>
    {html_list(lang_lines)}
  </div>

  <div class=\"section\">
    <h2>Liens</h2>
    {html_list(link_lines)}
  </div>

  <footer style=\"margin-top:24px; color:#777;\">Généré le {today}</footer>
</body>
</html>
"""

    return text_content, html


def tk_html_escape(s: str) -> str:
    return (
        s.replace("&", "&amp;")
         .replace("<", "&lt;")
         .replace(">", "&gt;")
         .replace('"', "&quot;")
         .replace("'", "&#39;")
    )


def generate_cv_text_and_html(
    full_name: str,
    email: str,
    phone: str,
    location: str,
    target_title: str,
    job_description: str,
    skills_text: str,
    experience_text: str,
    education_text: str,
    certs_text: str,
    languages_text: str,
    links_text: str,
) -> Tuple[str, str]:
    jd_keywords = extract_keywords((target_title or "") + "\n" + (job_description or ""))
    skills_sorted = tailor_skills(skills_text or "", jd_keywords)
    return compose_cv(
        full_name=full_name or "",
        email=email or "",
        phone=phone or "",
        location=location or "",
        target_title=target_title or "",
        job_desc=job_description or "",
        skills_sorted=skills_sorted,
        experience_text=experience_text or "",
        education_text=education_text or "",
        certs_text=certs_text or "",
        languages_text=languages_text or "",
        links_text=links_text or "",
    )


def start_gui():
    try:
        import tkinter as tk  # type: ignore
        from tkinter import filedialog, messagebox  # type: ignore
        from tkinter import scrolledtext  # type: ignore
    except Exception as e:
        print("tkinter indisponible dans cet environnement:", e)
        print("Utilisez le mode CLI: python3 cv_generator.py --cli --help")
        return

    root = tk.Tk()
    root.title("Générateur de CV ciblé")
    root.geometry("1000x700")

    # Left panel (inputs)
    left = tk.Frame(root)
    left.pack(side=tk.LEFT, fill=tk.BOTH, expand=False, padx=10, pady=10)

    # Right panel (job + preview)
    right = tk.Frame(root)
    right.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=10, pady=10)

    # Personal info
    lbl_title = tk.Label(left, text="Informations personnelles", font=("Helvetica", 12, "bold"))
    lbl_title.grid(row=0, column=0, columnspan=2, sticky="w", pady=(0, 6))

    tk.Label(left, text="Nom complet").grid(row=1, column=0, sticky="e")
    entry_name = tk.Entry(left, width=36)
    entry_name.grid(row=1, column=1, sticky="w")

    tk.Label(left, text="Email").grid(row=2, column=0, sticky="e")
    entry_email = tk.Entry(left, width=36)
    entry_email.grid(row=2, column=1, sticky="w")

    tk.Label(left, text="Téléphone").grid(row=3, column=0, sticky="e")
    entry_phone = tk.Entry(left, width=36)
    entry_phone.grid(row=3, column=1, sticky="w")

    tk.Label(left, text="Localisation").grid(row=4, column=0, sticky="e")
    entry_location = tk.Entry(left, width=36)
    entry_location.grid(row=4, column=1, sticky="w")

    # Skills
    tk.Label(left, text="Compétences (1 par ligne ou séparées par ,)").grid(row=5, column=0, columnspan=2, sticky="w", pady=(10, 0))
    skills_text = scrolledtext.ScrolledText(left, width=44, height=10)
    skills_text.grid(row=6, column=0, columnspan=2, sticky="w")

    # Experience
    tk.Label(left, text="Expériences (puces ou lignes)").grid(row=7, column=0, columnspan=2, sticky="w", pady=(10, 0))
    exp_text = scrolledtext.ScrolledText(left, width=44, height=10)
    exp_text.grid(row=8, column=0, columnspan=2, sticky="w")

    # Education, certs, languages, links
    tk.Label(left, text="Formation").grid(row=9, column=0, columnspan=2, sticky="w", pady=(10, 0))
    edu_text = scrolledtext.ScrolledText(left, width=44, height=4)
    edu_text.grid(row=10, column=0, columnspan=2, sticky="w")

    tk.Label(left, text="Certifications").grid(row=11, column=0, columnspan=2, sticky="w", pady=(10, 0))
    cert_text = scrolledtext.ScrolledText(left, width=44, height=4)
    cert_text.grid(row=12, column=0, columnspan=2, sticky="w")

    tk.Label(left, text="Langues").grid(row=13, column=0, columnspan=2, sticky="w", pady=(10, 0))
    lang_text = scrolledtext.ScrolledText(left, width=44, height=3)
    lang_text.grid(row=14, column=0, columnspan=2, sticky="w")

    tk.Label(left, text="Liens (GitHub, LinkedIn, portfolio)").grid(row=15, column=0, columnspan=2, sticky="w", pady=(10, 0))
    links_text_widget = scrolledtext.ScrolledText(left, width=44, height=3)
    links_text_widget.grid(row=16, column=0, columnspan=2, sticky="w")

    # Right: job description + preview
    lbl_job = tk.Label(right, text="Offre / Description du poste", font=("Helvetica", 12, "bold"))
    lbl_job.pack(anchor="w")

    entry_title_frame = tk.Frame(right)
    entry_title_frame.pack(fill=tk.X, pady=(4, 6))

    tk.Label(entry_title_frame, text="Intitulé du poste").pack(side=tk.LEFT)
    entry_job_title = tk.Entry(entry_title_frame)
    entry_job_title.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(6, 0))

    job_desc = scrolledtext.ScrolledText(right, height=10)
    job_desc.pack(fill=tk.BOTH, expand=False)

    btns = tk.Frame(right)
    btns.pack(fill=tk.X, pady=8)

    preview = scrolledtext.ScrolledText(right)
    preview.pack(fill=tk.BOTH, expand=True)

    def on_generate():
        full_name = entry_name.get().strip()
        if not full_name:
            messagebox.showerror("Erreur", "Veuillez renseigner au moins le nom complet.")
            return

        job_title = entry_job_title.get()
        jd_text = job_desc.get("1.0", tk.END)
        text_cv, _ = generate_cv_text_and_html(
            full_name=full_name,
            email=entry_email.get(),
            phone=entry_phone.get(),
            location=entry_location.get(),
            target_title=job_title,
            job_description=jd_text,
            skills_text=skills_text.get("1.0", tk.END),
            experience_text=exp_text.get("1.0", tk.END),
            education_text=edu_text.get("1.0", tk.END),
            certs_text=cert_text.get("1.0", tk.END),
            languages_text=lang_text.get("1.0", tk.END),
            links_text=links_text_widget.get("1.0", tk.END),
        )

        preview.delete("1.0", tk.END)
        preview.insert(tk.END, text_cv)
        preview.tag_remove("match", "1.0", tk.END)

    def on_save_text():
        content = preview.get("1.0", tk.END).strip()
        if not content:
            on_generate()
            content = preview.get("1.0", tk.END).strip()
            if not content:
                return
        path = filedialog.asksaveasfilename(defaultextension=".txt", filetypes=[("Texte", ".txt"), ("Tous", ".*")])
        if not path:
            return
        try:
            with open(path, "w", encoding="utf-8") as f:
                f.write(content)
            messagebox.showinfo("Succès", f"CV enregistré: {path}")
        except Exception as e:
            messagebox.showerror("Erreur", str(e))

    def on_save_html():
        full_name = entry_name.get().strip()
        if not full_name:
            messagebox.showerror("Erreur", "Veuillez renseigner au moins le nom complet.")
            return

        job_title = entry_job_title.get()
        jd_text = job_desc.get("1.0", tk.END)
        _, html_cv = generate_cv_text_and_html(
            full_name=full_name,
            email=entry_email.get(),
            phone=entry_phone.get(),
            location=entry_location.get(),
            target_title=job_title,
            job_description=jd_text,
            skills_text=skills_text.get("1.0", tk.END),
            experience_text=exp_text.get("1.0", tk.END),
            education_text=edu_text.get("1.0", tk.END),
            certs_text=cert_text.get("1.0", tk.END),
            languages_text=lang_text.get("1.0", tk.END),
            links_text=links_text_widget.get("1.0", tk.END),
        )

        path = filedialog.asksaveasfilename(defaultextension=".html", filetypes=[("HTML", ".html"), ("Tous", ".*")])
        if not path:
            return
        try:
            with open(path, "w", encoding="utf-8") as f:
                f.write(html_cv)
            messagebox.showinfo("Succès", f"CV HTML enregistré: {path}")
        except Exception as e:
            messagebox.showerror("Erreur", str(e))

    generate_btn = tk.Button(btns, text="Générer", command=on_generate)
    generate_btn.pack(side=tk.LEFT)

    save_txt_btn = tk.Button(btns, text="Exporter .txt", command=on_save_text)
    save_txt_btn.pack(side=tk.LEFT, padx=8)

    save_html_btn = tk.Button(btns, text="Exporter .html", command=on_save_html)
    save_html_btn.pack(side=tk.LEFT)

    root.mainloop()


def _read_text_or_file(text_value: str, file_path: str) -> str:
    if file_path:
        try:
            with open(file_path, "r", encoding="utf-8") as f:
                return f.read()
        except Exception as e:
            raise SystemExit(f"Impossible de lire {file_path}: {e}")
    return text_value or ""


def _sanitize_filename(s: str) -> str:
    import re as _re
    base = _re.sub(r"[^A-Za-z0-9_-]+", "_", s.strip())
    return base or "cv"


def run_cli():
    import argparse

    parser = argparse.ArgumentParser(description="Générer un CV ciblé (CLI)")
    parser.add_argument("--gui", action="store_true", help="Lancer l'interface graphique (si disponible)")

    parser.add_argument("--nom", dest="full_name", default="", help="Nom complet")
    parser.add_argument("--email", dest="email", default="")
    parser.add_argument("--tel", dest="phone", default="")
    parser.add_argument("--lieu", dest="location", default="", help="Localisation")
    parser.add_argument("--titre", dest="title", default="", help="Intitulé du poste visé")

    parser.add_argument("--offre-text", dest="offer_text", default="", help="Texte de l'offre")
    parser.add_argument("--offre-file", dest="offer_file", default="", help="Fichier contenant l'offre")

    parser.add_argument("--skills", dest="skills_text", default="", help="Compétences (lignes ou virgules)")
    parser.add_argument("--skills-file", dest="skills_file", default="")

    parser.add_argument("--exp", dest="exp_text", default="", help="Expériences (lignes)")
    parser.add_argument("--exp-file", dest="exp_file", default="")

    parser.add_argument("--edu", dest="edu_text", default="", help="Formations (lignes)")
    parser.add_argument("--edu-file", dest="edu_file", default="")

    parser.add_argument("--certs", dest="certs_text", default="", help="Certifications (lignes)")
    parser.add_argument("--certs-file", dest="certs_file", default="")

    parser.add_argument("--lang", dest="lang_text", default="", help="Langues (lignes)")
    parser.add_argument("--lang-file", dest="lang_file", default="")

    parser.add_argument("--links", dest="links_text", default="", help="Liens (lignes)")
    parser.add_argument("--links-file", dest="links_file", default="")

    parser.add_argument("--out-txt", dest="out_txt", default="", help="Chemin du .txt de sortie")
    parser.add_argument("--out-html", dest="out_html", default="", help="Chemin du .html de sortie")

    args = parser.parse_args()

    if args.gui:
        start_gui()
        return

    offer = _read_text_or_file(args.offer_text, args.offer_file)
    skills = _read_text_or_file(args.skills_text, args.skills_file)
    exp = _read_text_or_file(args.exp_text, args.exp_file)
    edu = _read_text_or_file(args.edu_text, args.edu_file)
    certs = _read_text_or_file(args.certs_text, args.certs_file)
    lang = _read_text_or_file(args.lang_text, args.lang_file)
    links = _read_text_or_file(args.links_text, args.links_file)

    text_cv, html_cv = generate_cv_text_and_html(
        full_name=args.full_name,
        email=args.email,
        phone=args.phone,
        location=args.location,
        target_title=args.title,
        job_description=offer,
        skills_text=skills,
        experience_text=exp,
        education_text=edu,
        certs_text=certs,
        languages_text=lang,
        links_text=links,
    )

    # Write outputs
    if args.out_txt:
        with open(args.out_txt, "w", encoding="utf-8") as f:
            f.write(text_cv)
        print(f"TXT écrit -> {args.out_txt}")
    else:
        print(text_cv)

    out_html_path = args.out_html or f"cv_{_sanitize_filename(args.full_name or 'profil')}.html"
    with open(out_html_path, "w", encoding="utf-8") as f:
        f.write(html_cv)
    print(f"HTML écrit -> {out_html_path}")


if __name__ == "__main__":
    run_cli()
