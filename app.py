from flask import Flask, render_template_string

app = Flask(__name__)

BASE = "https://public.tableau.com/views/e_v/"

# Tableau Public par publish hue views ke naam (workbook: e_v)
VIEWS = [
    {"title": "EV Market Performance Dashboard", "name": "EVMarketPerformance", "height": 900},
    {"title": "EV Insights Dashboard", "name": "EVInsights", "height": 900},
    {"title": "EV Market Story", "name": "EVMarketStory", "height": 900},
]

PAGE = """
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Electric Vehicle Market Performance & Insights</title>
  <script type="module"
    src="https://public.tableau.com/javascripts/api/tableau.embedding.3.latest.min.js"></script>
  <style>
    body { font-family: Arial, sans-serif; margin: 0; background: #f4f7fb; color: #1f2d3d; }
    header { background: #0b5ed7; color: white; padding: 18px 24px; }
    header h1 { margin: 0; font-size: 24px; }
    header p { margin: 4px 0 0; opacity: .9; }
    nav { background: #fff; padding: 10px 24px; position: sticky; top: 0;
          box-shadow: 0 1px 4px rgba(0,0,0,.1); z-index: 5; }
    nav a { margin-right: 18px; text-decoration: none; color: #0b5ed7; font-weight: bold; }
    section { max-width: 1200px; margin: 24px auto; padding: 0 16px; }
    section h2 { margin-bottom: 8px; }
    .card { background: #fff; border-radius: 8px; padding: 8px;
            box-shadow: 0 1px 6px rgba(0,0,0,.12); }
    tableau-viz { width: 100%; display: block; }
    footer { text-align: center; padding: 16px; color: #6b7a8c; }
  </style>
</head>
<body>
  <header>
    <h1>Electric Vehicle Market Performance &amp; Insights</h1>
    <p>Interactive Tableau dashboards and story</p>
  </header>

  <nav>
    {% for v in views %}
      <a href="#{{ v.name }}">{{ v.title }}</a>
    {% endfor %}
  </nav>

  {% for v in views %}
  <section id="{{ v.name }}">
    <h2>{{ v.title }}</h2>
    <div class="card">
      <tableau-viz src="{{ base }}{{ v.name }}"
                   toolbar="bottom"
                   hide-tabs
                   style="height: {{ v.height }}px;">
      </tableau-viz>
    </div>
  </section>
  {% endfor %}

  <footer>Built with Tableau Public and Flask</footer>
</body>
</html>
"""


@app.route("/")
def home():
    return render_template_string(PAGE, views=VIEWS, base=BASE)


if __name__ == "__main__":
    app.run(debug=True)
