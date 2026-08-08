# views.py
import json

from django.shortcuts import render



def Exhkd(request):
    return render(request, "exchange_hkd.html")

def predict_Ex_h(request):
    return render(request, "predict_Ex_hkd.html")
