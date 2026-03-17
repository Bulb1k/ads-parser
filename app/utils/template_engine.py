from jinja2 import Environment, FileSystemLoader
from app.core.config import settings

jinja_env = Environment(loader=FileSystemLoader(str(settings.TEMPLATES_DIR)), autoescape=True)

def render_template(template_name: str, **context: object) -> str:
    return jinja_env.get_template(template_name).render(**context)
