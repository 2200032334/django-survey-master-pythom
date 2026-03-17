from django.shortcuts import render, get_object_or_404, redirect
from .models import survey
from .forms import SurveyForm

def survey_create(request):
    if request.method == 'POST':
        form = SurveyForm(request.POST)
        if form.is_valid():
            survey = form.save(commit=False)
            survey.author = request.user
            survey.save()
            return redirect('survey_detail', pk=survey.pk)
    else:
        form = SurveyForm()
    return render(request, 'survey/survey_create.html', {'form': form})

def survey_detail(request, pk):
    survey = get_object_or_404(Survey, pk=pk)
    return render(request, 'survey/survey_detail.html', {'survey': survey})

def survey_edit(request, pk):
    survey = get_object_or_404(Survey, pk=pk)
    if request.method == 'POST':
        form = SurveyForm(request.POST, instance=survey)
        if form.is_valid():
            survey = form.save(commit=False)
            survey.author = request.user
            survey.save()
            return redirect('survey_detail', pk=survey.pk)
    else:
        form = SurveyForm(instance=survey)
    return render(request, 'survey/survey_edit.html', {'form': form})
