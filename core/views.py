from django.shortcuts import render

def index(request):
    context = {
        'curso': 'Bem-vindo ao meu primeiro template Django',
        'curso2': 'Djando é top'
    }
    return render(request, 'index.html', context)

def contato(request):
    return render(request, 'contato.html')