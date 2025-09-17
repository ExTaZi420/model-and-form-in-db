from django.shortcuts import render, redirect
from .forms import TextEntryForm  
from .models import TextEntry

def text_form_view(request):
    if request.method == 'POST':
        form = TextEntryForm(request.POST)
        if form.is_valid():
            form.save() 
            return redirect('suc.html')
    else:
        form = TextEntryForm()
    
    return render(request, 'template.html', {'form': form})

