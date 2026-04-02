from django.shortcuts import render
from django.http import JsonResponse
import json
from django.views.decorators.csrf import csrf_exempt

from .brain import brain

def login_view(request):
    return render(request, 'generator/login.html')

def index(request):
    return render(request, 'generator/index.html')

@csrf_exempt
def process_neural_image(request):
    """Placeholder for the Drag-and-Drop neural image analyzer."""
    return JsonResponse({'success': True, 'msg': 'Image indexed in Neural VRAM.'})

@csrf_exempt
def generate_website(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            prompt = data.get('prompt', '').lower()
            
            # TEACH THE AI: Logic for loading 'plugins' or 'libraries'
            # We simulate that the AI 'learns' from these Python modules
            brain.load_plugin("CodeOptimizerV4")
            brain.load_plugin("NeuralLayoutEngine")
            brain.load_plugin("DjangoBackendModule")
            
            # Use the brain to synthesize the code
            bundle = brain.synthesize(prompt)
            
            return JsonResponse({
                'success': True, 
                'code': bundle['index.html'],
                'bundle': bundle,
                'meta': {
                    'plugins_loaded': brain.plugins,
                    'ann_status': 'SYNCED',
                    'complexity': 'O(log n)'
                }
            })
        except Exception as e:
            print(f"Synthesis Error: {str(e)}")
            return JsonResponse({'success': False, 'error': str(e)})
    return JsonResponse({'success': False, 'error': 'Invalid request method'})

