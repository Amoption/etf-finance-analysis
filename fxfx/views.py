from django.shortcuts import render

from fxfx.get_ExRate import calculate_future_depreciation_from_history


def fxfx(request):
    return render(request, "fxfx.html")

def get_grid2(request):
    return render(request, "etf_graid2.html")

def get_grid(request):
    return render(request, "etf_graid.html")


def get_grid3(request):
    return render(request, "etf_graid3.html")

def get_ai(request):
    return render(request, "etf_ai.html")

def change_turn_ai(request):
    return render(request, "change_turnover_ai.html")