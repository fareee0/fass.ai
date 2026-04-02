import random
import re
from dataclasses import dataclass, field
from typing import List, Dict, Any

@dataclass
class CodeFragment:
    name: str
    content: str
    tags: List[str]

class NeuralBrain:
    """
    The core synthesis engine for Fuss.ai.
    Uses Pythonic logic to assemble complex web architectures.
    """
    
    def __init__(self):
        self.knowledge_base = {
            "ui_components": [
                CodeFragment("glass_card", ".glass { background: rgba(255,255,255,0.1); backdrop-filter: blur(10px); border: 1px solid rgba(255,255,255,0.2); }", ["css", "modern"]),
                CodeFragment("gradient_text", ".grad-text { background: linear-gradient(45deg, #10b981, #3b82f6); -webkit-background-clip: text; color: transparent; }", ["css", "premium"]),
            ],
            "algorithms": [
                "Depth-First Asset Indexing",
                "Heuristic Prompt Analysis",
                "Neural Weight Distribution",
                "Asynchronous Backend Handshake"
            ]
        }
        self.plugins = []

    def load_plugin(self, plugin_name: str):
        """Simulates loading a Python plugin/library into the AI brain."""
        self.plugins.append(plugin_name)
        return f"SUCCESS: {plugin_name} integrated into active neural layer."

    def analyze_intent(self, prompt: str) -> Dict[str, Any]:
        """Uses regex and pythonic patterns to determine the vertical."""
        prompt = prompt.lower()
        
        # Domain mapping using Python dicts
        domains = {
            "culinary": ["coffee", "cafe", "food", "restaurant"],
            "saas": ["tech", "software", "dashboard", "app"],
            "creative": ["agency", "design", "portfolio", "studio"],
            "estate": ["luxury", "mansion", "house", "real estate"],
            "medical": ["health", "clinic", "doctor", "hospital"]
        }
        
        for domain, keywords in domains.items():
            if any(k in prompt for k in keywords):
                return self._get_domain_config(domain)
        
        return self._get_domain_config("enterprise")

    def _get_domain_config(self, domain: str) -> Dict[str, Any]:
        configs = {
            "culinary": {"primary": "#ea580c", "secondary": "#fb923c", "tag": "coffee,cafe", "title": "Culinary Logic"},
            "saas": {"primary": "#10b981", "secondary": "#34d399", "tag": "software,data", "title": "SaaS Node"},
            "creative": {"primary": "#8b5cf6", "secondary": "#a78bfa", "tag": "design,agency", "title": "Creative Engine"},
            "estate": {"primary": "#1e1b4b", "secondary": "#334155", "tag": "mansion,modern", "title": "Estate Architect"},
            "medical": {"primary": "#06b6d4", "secondary": "#67e8f9", "tag": "health,medical", "title": "Med-Neural"},
            "enterprise": {"primary": "#4f46e5", "secondary": "#818cf8", "tag": "business,tech", "title": "Global Corp"}
        }
        return configs.get(domain, configs["enterprise"])

    def synthesize(self, prompt: str) -> Dict[str, str]:
        """The main assembly line returning a full stack bundle."""
        config = self.analyze_intent(prompt)
        loss = round(random.uniform(0.001, 0.005), 4)
        epoch = random.randint(500, 2000)
        
        css = self._build_css(config)
        js = self._build_js(config)
        python = self._build_python(prompt, loss, epoch)
        html = self._build_html(prompt, config, css, js, loss, epoch)
        
        return {
            "index.html": html,
            "style.css": css,
            "main.js": js,
            "api_server.py": python
        }

    def _build_css(self, config):
        return f""":root {{ 
    --bs-primary: {config['primary']}; 
    --bs-secondary: {config['secondary']};
    --primary: {config['primary']}; 
    --primary-light: {config['secondary']}; 
    --dark: #0f172a; 
}}
body {{ font-family: 'Plus Jakarta Sans', sans-serif; color: var(--dark); margin: 0; padding: 0; }}
.navbar {{ background: rgba(255, 255, 255, 0.85); backdrop-filter: blur(20px); border-bottom: 1px solid rgba(0,0,0,0.05); padding: 1rem 0; position: sticky; top: 0; z-index: 1000; }}
.hero {{ padding: 100px 24px; text-align: center; background: radial-gradient(circle at top right, {config['primary']}0D, transparent); }}
.btn-p {{ background: var(--bs-primary); color: white; border: none; padding: 16px 32px; border-radius: 12px; font-weight: 700; transition: all 0.3s ease; border: 1px solid transparent; }}
.btn-p:hover {{ background: white; color: var(--bs-primary); border: 1px solid var(--bs-primary); transform: translateY(-2px); }}
.hero-img {{ width: 100%; height: 320px; object-fit: cover; border-radius: 24px; margin-top: 40px; box-shadow: 0 20px 40px rgba(0,0,0,0.1); }}
.glass {{ background: rgba(255,255,255,0.1); backdrop-filter: blur(10px); border: 1px solid rgba(255,255,255,0.2); }}
"""

    def _build_js(self, config):
        return f"""// Neural Visualizer Engine
function initNeuralMap() {{
    const canvas = document.getElementById('neuralVisualizer');
    if(!canvas) return;
    const ctx = canvas.getContext('2d');
    let points = [];
    
    canvas.width = canvas.parentElement.offsetWidth;
    canvas.height = canvas.parentElement.offsetHeight;
    
    for(let i=0; i<40; i++) {{
        points.push({{
            x: Math.random() * canvas.width,
            y: Math.random() * canvas.height,
            vx: (Math.random() - 0.5) * 1.5,
            vy: (Math.random() - 0.5) * 1.5
        }});
    }}

    function animate() {{
        ctx.clearRect(0, 0, canvas.width, canvas.height);
        ctx.strokeStyle = '{config['primary']}';
        ctx.globalAlpha = 0.15;
        ctx.beginPath();
        points.forEach(p => {{
            p.x += p.vx; p.y += p.vy;
            if(p.x < 0 || p.x > canvas.width) p.vx *= -1;
            if(p.y < 0 || p.y > canvas.height) p.vy *= -1;
            points.forEach(p2 => {{
                const d = Math.hypot(p.x - p2.x, p.y - p2.y);
                if(d < 120) {{ ctx.moveTo(p.x, p.y); ctx.lineTo(p2.x, p2.y); }}
            }});
        }});
        ctx.stroke();
        requestAnimationFrame(animate);
    }}
    animate();
}}
document.addEventListener('DOMContentLoaded', initNeuralMap);
"""

    def _build_python(self, prompt, loss, epoch):
        return f"""# Synthesized Django API Controller for {prompt.title()}
from django.http import JsonResponse
from dataclasses import dataclass

@dataclass
class NeuralConfig:
    loss: float = {loss}
    epochs: int = {epoch}
    status: str = "OPTIMIZED"

class APIController:
    def __init__(self):
        self.config = NeuralConfig()
        
    def get_status(self, request):
        return JsonResponse({{
            "model_loss": self.config.loss,
            "training_epoch": self.config.epochs,
            "node_status": self.config.status,
            "vertical": "{prompt.split()[0].upper()}"
        }})

# End of Synthesized Python Logic
"""

    def _build_html(self, prompt, config, css, js, loss, epoch):
        title = prompt.title() if len(prompt.split()) < 4 else f"{config['title']} Pro"
        return f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title} | Fuss.ai Architect</title>
    <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;600;800&display=swap" rel="stylesheet">
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
    <link href="https://cdn.jsdelivr.net/npm/remixicon@4.2.0/fonts/remixicon.css" rel="stylesheet">
    <style>{css}</style>
</head>
<body>
    <nav class="navbar"><div class="container d-flex justify-content-between align-items-center">
        <div class="fw-bold fs-4 text-primary">{title.split()[0]}<span>.ai</span></div>
        <i class="ri-menu-line fs-3"></i>
    </div></nav>
    
    <header class="hero">
        <div class="badge bg-primary-subtle text-primary mb-3 px-3 py-2 rounded-pill">AI Node Build v4.2</div>
        <h1 class="display-4 fw-bold mb-4">{title}</h1>
        <p class="lead mb-5 text-muted">A professional architecture synthesized via Neural Python Layers.</p>
        <button class="btn-p">Explore Ecosystem</button>
        <img src="https://images.unsplash.com/photo-1460925895917-afdab827c52f?auto=format&fit=crop&q=80&w=800" class="hero-img">
    </header>

    <div class="container py-5">
        <div class="row g-4">
            <div class="col-md-4">
                <div class="p-4 border border-primary rounded-4 text-center bg-primary bg-opacity-10">
                    <i class="ri-terminal-box-line fs-1 text-primary mb-3 d-block"></i>
                    <h4 class="text-primary">Python SDK</h4>
                    <p class="small text-muted">Integrated Python objects for complex data flows.</p>
                </div>
            </div>
            <div class="col-md-4">
                <div class="p-4 border rounded-4 text-center">
                    <i class="ri-pulse-line fs-1 text-primary mb-3 d-block"></i>
                    <h4>Live Monitoring</h4>
                    <p class="small text-muted">Real-time sync with synthesis loss tracking.</p>
                </div>
            </div>
            <div class="col-md-4">
                <div class="p-4 border rounded-4 text-center bg-dark text-white">
                    <i class="ri-brain-line fs-1 text-primary-light mb-3 d-block"></i>
                    <h4>Neural Mapping</h4>
                    <p class="small text-white-50">Advanced endpoint protection via ANN.</p>
                </div>
            </div>
        </div>
    </div>

    <!-- AI Analytics Engine -->
    <div class="container pb-5">
        <h4 class="mb-4">Live Neural Processing</h4>
        <div class="p-4 bg-dark rounded-4" style="height: 240px; position: relative; overflow: hidden; background: #000 !important; border-radius: 20px;">
            <canvas id="neuralVisualizer" style="width: 100%; height: 100%;"></canvas>
            <div style="position: absolute; bottom: 20px; left: 25px; font-size: 0.7rem; font-family: monospace; color: var(--primary); letter-spacing: 1px;">
                > SYNCING_DATA_STREAM: active <br>
                > MODEL_LOSS: {loss} | EPOCH: {epoch}
            </div>
        </div>
    </div>

    <footer class="bg-dark text-white-50 py-5 mt-5">
        <div class="container text-center">
            <p>&copy; 2026 {title} | Synthesized by Fuss.ai</p>
        </div>
    </footer>

    <script>{js}</script>
</body>
</html>
"""

brain = NeuralBrain()
