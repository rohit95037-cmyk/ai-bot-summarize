from django.shortcuts import render
from .utils import get_ai_summary, scrape_article_text
from .models import SummaryTask

def home(request):
    summary = None
    error = None
    history = SummaryTask.objects.all().order_by('-created_at')[:5]
    
    if request.method == "POST":
        url = request.POST.get("url")
        text = scrape_article_text(url)
        
        if text and len(text) > 100:
            summary = get_ai_summary(text)
            if "AI Error" not in summary:
                SummaryTask.objects.create(url=url, summary_text=summary)
                history = SummaryTask.objects.all().order_by('-created_at')[:5]
        else:
            error = "We couldn't find enough content on that page."
            
    return render(request, "summarizer/home.html", {
        "summary": summary, 
        "error": error,
        "history": history
    })