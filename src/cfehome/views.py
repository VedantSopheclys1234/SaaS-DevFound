from django.http import HttpResponse
from vistis.models import PageVisit

def home_page_view(request, *args, **kwargs):
    queryset = PageVisit.objects.all()
    PageVisit.objects.create(page="Home")
    return HttpResponse("<h1>Home Page</h1>")