from django.shortcuts import get_object_or_404, render
from django.http import HttpResponseRedirect
from django.urls import reverse
from .models import Question, Choice
from django.template import loader
from django.shortcuts import get_object_or_404, render
from django.http import Http404
from django.http import HttpResponse

# Sual siyahısı (index)
def index(request):
    latest_question_list = Question.objects.order_by("-pub_date")[:5]
    template = loader.get_template("polls/index.html")
    context = {"latest_question_list": latest_question_list}
    return render(request, "polls/index.html", context)

# Sualın detal səhifəsi
def detail(request, question_id):
    try:
        question = get_object_or_404(Question, pk=question_id)
    except Question.DoesNotExist:
        raise Http404("Question does not exist")
    return render(request, "polls/detail.html", {"question": question})


# Səsvermə funksiyası
def vote(request, question_id):
    question = get_object_or_404(Question, pk=question_id)
    try:
        selected_choice = question.choice_set.get(pk=request.POST["choice"])
    except (KeyError, Choice.DoesNotExist):
        # Əgər variant seçilməyibsə, səhifəni yenidən göstər və xəta mesajı yaz
        return render(request, "polls/detail.html", {
            "question": question,
            "error_message": "Siz cavab variantı seçmədiniz.",
        })
    else:
        selected_choice.votes += 1
        selected_choice.save()
        # Redirect — istifadəçini nəticə səhifəsinə yönləndir
        return HttpResponseRedirect(reverse("polls:results", args=(question.id,)))


# Nəticə səhifəsi
def results(request, question_id):
    response = "You're looking at the results of question %s."
    return HttpResponse(response % question_id)






# Create your views here.


# Leave the rest of the views (detail, results, vo

from django.db.models import F
from django.http import HttpResponse, HttpResponseRedirect
from django.shortcuts import get_object_or_404, render
from django.urls import reverse

from .models import Choice, Question


# ...
from django.shortcuts import render, get_object_or_404, redirect
from django.urls import reverse

def vote(request, question_id):
    question = get_object_or_404(Question, pk=question_id)
    try:
        selected_choice = question.choice_set.get(pk=request.POST['choice'])
    except (KeyError, Choice.DoesNotExist):
        return render(request, 'polls/detail.html', {
            'question': question,
            'error_message': "Siz seçim etməmisiniz.",
        })
    else:
        selected_choice.votes += 1
        selected_choice.save()
        # Cavab mütləq qaytarılmalıdır
        return HttpResponseRedirect(reverse('polls:results', args=(question.id,)))

    
    from django.shortcuts import get_object_or_404, render


def results(request, question_id):
    question = get_object_or_404(Question, pk=question_id)
    return render(request, "polls/results.html", {"question": question})

from django.db.models import F
from django.http import HttpResponseRedirect
from django.shortcuts import get_object_or_404, render
from django.urls import reverse
from django.views import generic

from .models import Choice, Question


class IndexView(generic.ListView):
    template_name = "polls/index.html"
    context_object_name = "latest_question_list"

    def get_queryset(self):
        """Return the last five published questions."""
        return Question.objects.order_by("-pub_date")[:5]


class DetailView(generic.DetailView):
    ...

    def get_queryset(self):
        """
        Excludes any questions that aren't published yet.
        """
        return Question.objects.filter(pub_date__lte=timezone.now())


class ResultsView(generic.DetailView):
    model = Question
    template_name = "polls/results.html"


from django.shortcuts import render, get_object_or_404, redirect
from django.urls import reverse

def vote(request, question_id):
    question = get_object_or_404(Question, pk=question_id)
    try:
        selected_choice = question.choice_set.get(pk=request.POST['choice'])
    except (KeyError, Choice.DoesNotExist):
        return render(request, 'polls/detail.html', {
            'question': question,
            'error_message': "Siz seçim etməmisiniz.",
        })
    else:
        selected_choice.votes += 1
        selected_choice.save()
        # Cavab mütləq qaytarılmalıdır
        return HttpResponseRedirect(reverse('polls:results', args=(question.id,)))

from django.utils import timezone
def get_queryset(self):
    """
    Return the last five published questions (not including those set to be
    published in the future).
    """
    return Question.objects.filter(pub_date__lte=timezone.now()).order_by("-pub_date")[
        :5
    ]

