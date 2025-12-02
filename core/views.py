from django.shortcuts import render
from utils import add_skills

# Create your views here.
def index(request):
    add_skills()
    return render(request, 'index.html')