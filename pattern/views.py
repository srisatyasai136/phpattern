import pandas as pd
from django.shortcuts import render

def index(request):
    # Get the current index from the URL, default to 0
    index = int(request.GET.get('index', 0))
    
    # Load just the specific row to save memory
    df = pd.read_csv('phone_lock_patterns.csv', skiprows=range(1, index + 1), nrows=1)
    
    current_pattern = str(df.iloc[0]['Pattern'])
    total_patterns = 389112 # Total from our generation
    
    context = {
        'pattern': current_pattern,
        'index': index,
        'next_index': index + 1 if index < total_patterns - 1 else 0,
        'prev_index': index - 1 if index > 0 else total_patterns - 1,
    }
    return render(request, 'stepper.html', context)