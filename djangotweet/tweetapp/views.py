from django.shortcuts import render, redirect
from . import models
from django.urls import reverse, reverse_lazy
from .forms import AddTweetForm
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.views.generic import FormView, CreateView

def listtweet(request):
    all_tweets = models.Tweet.objects.all()
    tweet_dict = {'tweets': all_tweets}
    return render(request, 'tweetapp/listtweet.html', context=tweet_dict)
@login_required(login_url='/login/')
def addtweet(request):
    if request.method == 'POST':
        message = request.POST.get('message')
        models.Tweet.objects.create(username=request.user, message=message)
        return redirect('tweetapp:listtweet')
    else:
        return render(request, 'tweetapp/addtweet.html')

def addtweetbyform(request):
    if request.method == 'POST':
        form = AddTweetForm(request.POST)
        if form.is_valid():
            nickname = form.cleaned_data['nickname']
            message = form.cleaned_data['message']
            models.Tweet.objects.create(nickname=nickname, message=message)
        print(request.POST)
        return redirect(reverse('tweetapp:listtweet'))
    else: 
        form = AddTweetForm()
        return render(request, 'tweetapp/addtweetbyform.html', {'form': form})
    
def addtweetbymodelform(request):
    if request.method == 'POST':
        form = AddTweetForm(request.POST)
        if form.is_valid():
            nickname = form.cleaned_data['nickname']
            message = form.cleaned_data['message']
            models.Tweet.objects.create(nickname=nickname, message=message)
        return redirect(reverse('tweetapp:listtweet'))
    else:
        form = AddTweetForm()
        return render(request, 'tweetapp/addtweetbymodelform.html', {'form': form})

@login_required
def deletetweet(request, id):
    tweet = models.Tweet.objects.get(pk=id)
    if request.user == tweet.username:
        models.Tweet.objects.filter(pk=id).delete()
        return redirect(reverse('tweetapp:listtweet'))

class SignUpView(CreateView):
    form_class = UserCreationForm
    template_name = 'registration/signup.html'
    success_url = reverse_lazy('login')