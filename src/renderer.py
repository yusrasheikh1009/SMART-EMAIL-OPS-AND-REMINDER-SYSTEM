from jinja2 import Template

def render(subject, body, context):
    subject = Template(subject).render(context)
    body = Template(body).render(context)
    return subject, body