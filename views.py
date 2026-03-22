from django.shortcuts import render

def home(request):
    services = [
        {"title": "Import & Export", "description": "Global trade", "icon": "fas fa-ship"},
        {"title": "Shipping", "description": "Fast delivery", "icon": "fas fa-truck"},
        {"title": "Real Estate", "description": "Investment", "icon": "fas fa-building"},
        {"title": "Agencies", "description": "Partnerships", "icon": "fas fa-handshake"},
    ]
    return render(request, "core/home.html", {"services": services})


def services(request):
    return render(request, "core/services.html")


def contact(request):
    return render(request, "core/contact.html")