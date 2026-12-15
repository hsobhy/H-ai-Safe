
from .models import Threat, SafetyTip, Category
from django.shortcuts import render, get_object_or_404

def home(request):
    context = {
        "threat_count": Threat.objects.count(),
        "tip_count": SafetyTip.objects.count(),
        "category_count": Category.objects.count(),
        "featured_threats": Threat.objects.all()[:3],
    }
    return render(request, "core/home.html", context)

def threats(request):
    all_threats = Threat.objects.all()

    search = request.GET.get("search", "")
    category = request.GET.get("category", "")

    if search:
        all_threats = all_threats.filter(
            name__icontains=search
        )

    if category:
        all_threats = all_threats.filter(category=category)

    categories = Category.objects.all()

    return render(request, "core/threats.html", {
        "threats": all_threats,
        "categories": categories,
        "search": search,
        "selected_category": category,
    })


def tips(request):
    all_tips = SafetyTip.objects.all()

    search = request.GET.get("search", "")
    category = request.GET.get("category", "")

    if search:
        all_tips = all_tips.filter(title__icontains=search)

    if category:
        all_tips = all_tips.filter(category=category)

    categories = SafetyTip.objects.values_list(
        "category", flat=True
    ).distinct()

    return render(request, "core/tips.html", {
        "tips": all_tips,
        "categories": categories,
        "search": search,
        "selected_category": category,
    })


def about(request):
    return render(request, "core/about.html")


def threat_detail(request, threat_id):
    threat = get_object_or_404(Threat, threat_id=threat_id)
    return render(request, "core/threat_detail.html", {
        "threat": threat
    })
