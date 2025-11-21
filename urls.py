
"""from django.urls import path

from . import views

urlpatterns = [
    path("", views.index, name="index"),
]
"""

# polls/urls.py
from django.urls import path
from . import views

app_name = "polls"   # tövsiyə olunur — URL revers üçün
urlpatterns = [
    path("", views.IndexView.as_view(), name="index"),
    path("<int:pk>/", views.DetailView.as_view(), name="detail"),
    path("<int:pk>/results/", views.ResultsView.as_view(), name="results"),
    path("<int:question_id>/vote/", views.vote, name="vote"),
]

"""path("<int:question_id>/", views.detail, name="detail")"""
