import json
import re
from html import escape
from pathlib import Path
from urllib.parse import urlparse


ROOT = Path(__file__).resolve().parent
DATA_PATH = ROOT / "data" / "artist.json"
TEMPLATE_PATH = ROOT / "index.html"


def html_text(value):
    return escape(str(value or ""), quote=True)


def sample_badge(is_mock):
    if not is_mock:
        return ""
    return '<span class="sample-badge">Contenido de muestra · ficticio</span>'


def render_portrait(portrait):
    source = portrait.get("src")
    alt = portrait.get("alt", "")
    if source and isinstance(source, str) and source.startswith("assets/"):
        image_path = (ROOT / source).resolve()
        assets_path = (ROOT / "assets").resolve()
        if image_path.is_relative_to(assets_path) and image_path.is_file():
            decorative = ' alt=""' if not alt else f' alt="{html_text(alt)}"'
            return (
                f'<img class="portrait__image" src="/{html_text(source)}"'
                f'{decorative} loading="lazy">'
            )

    return (
        '<div class="portrait__stage" aria-hidden="true">'
        '<span class="portrait__initials">AS</span>'
        '<span class="portrait__mark">Retrato</span>'
        '</div>'
        f'<figcaption class="portrait__caption">'
        f'{html_text(portrait.get("placeholder", "Retrato pendiente"))}'
        f'{sample_badge(portrait.get("is_mock", True))}'
        '</figcaption>'
    )


def render_work_items(items):
    if not items:
        return '<li class="work-item"><p>Trayectoria pendiente de confirmar.</p></li>'

    rendered = []
    for item in items:
        rendered.append(
            '<li class="work-item">'
            '<div class="work-item__meta">'
            f'<span>{html_text(item.get("year", ""))}</span>'
            f'{sample_badge(item.get("is_mock", False))}'
            '</div>'
            f'<h4>{html_text(item.get("title", "Proyecto sin título"))}</h4>'
            f'<p>{html_text(item.get("role", "Rol pendiente de confirmar"))}</p>'
            '</li>'
        )
    return "\n".join(rendered)


def safe_http_url(value):
    if not isinstance(value, str):
        return ""
    parsed = urlparse(value)
    if parsed.scheme in {"http", "https"} and parsed.netloc:
        return value
    return ""


def render_events(events):
    if not 2 <= len(events) <= 3:
        raise ValueError("El JSON debe incluir entre 2 y 3 eventos.")

    rendered = []
    for event in events:
        date_value = html_text(event.get("date", ""))
        date_label = html_text(event.get("date_label", "Fecha por confirmar"))
        link = safe_http_url(event.get("url", ""))
        event_link = (
            f'<a class="event-card__link" href="{html_text(link)}">'
            'Información del evento <span aria-hidden="true">&rarr;</span></a>'
            if link
            else ""
        )
        rendered.append(
            '<li class="event-card">'
            '<div class="event-card__top">'
            f'<time datetime="{date_value}">{date_label}</time>'
            f'{sample_badge(event.get("is_mock", False))}'
            '</div>'
            f'<h3>{html_text(event.get("title", "Evento sin título"))}</h3>'
            '<dl class="event-card__details">'
            f'<div><dt>Lugar</dt><dd>{html_text(event.get("venue", "Por confirmar"))}</dd></div>'
            f'<div><dt>Participación</dt><dd>{html_text(event.get("role", "Por confirmar"))}</dd></div>'
            '</dl>'
            f'{event_link}'
            '</li>'
        )
    return "\n".join(rendered)


def render_social_links(links):
    rendered = []
    for link in links:
        url = safe_http_url(link.get("url", ""))
        if url and not link.get("is_mock", False):
            rendered.append(
                f'<li><a href="{html_text(url)}">'
                f'{html_text(link.get("label", "Perfil oficial"))}</a></li>'
            )
    return "\n".join(rendered)


def render_page(data):
    person = data["person"]
    email = person.get("email", {})
    email_value = email.get("value", "")
    valid_email = bool(re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email_value))

    confirmed_person = {
        "@context": "https://schema.org",
        "@type": "Person",
        "name": person["name"],
        "jobTitle": person["job_titles"],
        "description": "Directora y actriz de teatro.",
    }
    json_ld = json.dumps(confirmed_person, ensure_ascii=False)
    json_ld = (
        json_ld.replace("&", "\\u0026")
        .replace("<", "\\u003c")
        .replace(">", "\\u003e")
        .replace("\u2028", "\\u2028")
        .replace("\u2029", "\\u2029")
    )

    email_link = f"mailto:{html_text(email_value)}" if valid_email else "#"
    email_label = html_text(email_value) if valid_email else "Correo pendiente de confirmar"
    email_notice = sample_badge(email.get("is_mock", False))
    if not valid_email:
        email_notice = '<span class="sample-badge">Correo pendiente de confirmar</span>'

    replacements = {
        "TITLE": html_text(data["site"]["title"]),
        "DESCRIPTION": html_text(data["site"]["description"]),
        "JSON_LD": json_ld,
        "HERO_EYEBROW": html_text(data["hero"]["eyebrow"]),
        "HERO_HEADLINE": html_text(data["hero"]["headline"]),
        "HERO_INTRO": html_text(data["hero"]["intro"]),
        "PORTRAIT": render_portrait(data["about"].get("portrait", {})),
        "BIO_NOTICE": sample_badge(data["about"].get("is_mock", False)),
        "BIOGRAPHY": html_text(data["about"].get("biography", "")),
        "COLLABORATION_NOTICE": sample_badge(data["collaboration"].get("is_mock", False)),
        "COLLABORATION_TEXT": html_text(data["collaboration"].get("text", "")),
        "CREATIONS": render_work_items(data["experience"].get("creations", [])),
        "PARTICIPATIONS": render_work_items(data["experience"].get("participations", [])),
        "EVENTS": render_events(data.get("events", [])),
        "EMAIL_NOTICE": email_notice,
        "EMAIL_HREF": email_link,
        "EMAIL_LABEL": email_label,
        "SOCIAL_LINKS": render_social_links(person.get("social_links", [])),
    }

    template = TEMPLATE_PATH.read_text(encoding="utf-8")
    for key, value in replacements.items():
        template = template.replace("{{" + key + "}}", value)
    if re.search(r"\{\{[A-Z_]+\}\}", template):
        raise ValueError("La plantilla contiene campos sin reemplazar.")
    return template


def main():
    data = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    print(render_page(data), end="")


if __name__ == "__main__":
    main()
