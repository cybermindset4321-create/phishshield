from django.shortcuts import render

from .forms import EmailScanForm
from .models import ScanLog
from .services import classify_email, get_random_sample_email


def home(request):
    result = None
    score = None
    indicators = []

    if request.method == "GET" and request.GET.get("load_sample"):
        form = EmailScanForm(initial={"email_text": get_random_sample_email()})
    elif request.method == "POST":
        form = EmailScanForm(request.POST)
        if form.is_valid():
            email_text = form.cleaned_data["email_text"]
            result, score, indicators = classify_email(email_text)
            ScanLog.objects.create(email_text=email_text, prediction=result, score=score)
    else:
        form = EmailScanForm()

    return render(
        request,
        "home.html",
        {"form": form, "result": result, "score": score, "indicators": indicators},
    )
