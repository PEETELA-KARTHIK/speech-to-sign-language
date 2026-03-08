from django.http import HttpResponse
from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import login, logout
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
import nltk
from django.contrib.staticfiles import finders
from django.contrib.auth.decorators import login_required
from googletrans import Translator
import langdetect
import re


translator = Translator()

def remove_special_characters(text):
    # Allow only English letters (a-z, A-Z), numbers (0-9), and whitespace
    cleaned_text = re.sub(r'[^a-zA-Z0-9\s]', ' ', text)
    return cleaned_text


def detect_language(text):
    """Detect the language of the text."""
    try:
        return langdetect.detect(text)
    except langdetect.LangDetectException:
        return "unknown"



def home_view(request):
	return render(request,'home.html')


def about_view(request):
	return render(request,'about.html')


def contact_view(request):
	return render(request,'contact.html')

@login_required(login_url="login")
def animation_view(request):
    if request.method == 'POST':
        text = request.POST.get('sen', '').lower()

        detected_lang = detect_language(text)
        if detected_lang != "en":
            translated_text = translator.translate(text, dest="en").text  # No await, synchronous call
        else:
            translated_text = text
        translated_text=remove_special_characters(translated_text)
        translated_text=translated_text.lower()
        words = word_tokenize(translated_text)
        tagged = nltk.pos_tag(words)

        # Tense detection
        tense = {
            "future": sum(1 for word in tagged if word[1] == "MD"),
            "present": sum(1 for word in tagged if word[1] in ["VBP", "VBZ", "VBG"]),
            "past": sum(1 for word in tagged if word[1] in ["VBD", "VBN"]),
            "present_continuous": sum(1 for word in tagged if word[1] == "VBG"),
        }

        stop_words = set(stopwords.words("english"))
        lemmatizer = WordNetLemmatizer()

        filtered_text = [
            lemmatizer.lemmatize(w, pos='v') if p[1] in ['VBG', 'VBD', 'VBZ', 'VBN', 'NN'] else
            lemmatizer.lemmatize(w, pos='a') if p[1] in ['JJ', 'JJR', 'JJS', 'RBR', 'RBS'] else
            lemmatizer.lemmatize(w)
            for w, p in zip(words, tagged) if w not in stop_words
        ]

        probable_tense = max(tense, key=tense.get)

        '''if probable_tense == "past":
            filtered_text.insert(0, "Before")
        elif probable_tense == "future":
            if "Will" not in filtered_text:
                filtered_text.insert(0, "Will")
        elif probable_tense == "present_continuous":
            filtered_text.insert(0, "Now")'''

        words = []
        for w in filtered_text:
            path = f"{w}.mp4"
            if not finders.find(path):  # If word animation is missing, split into characters
                words.extend(list(w))
            else:
                words.append(w)

        return render(request, 'animation.html', {'words': words, 'text': translated_text})

    return render(request, 'animation.html')

def signup_view(request):
	if request.method == 'POST':
		form = UserCreationForm(request.POST)
		if form.is_valid():
			user = form.save()
			login(request,user)
			# log the user in
			return redirect('animation')
	else:
		form = UserCreationForm()
	return render(request,'signup.html',{'form':form})



def login_view(request):
	if request.method == 'POST':
		form = AuthenticationForm(data=request.POST)
		if form.is_valid():
			#log in user
			user = form.get_user()
			login(request,user)
			if 'next' in request.POST:
				return redirect(request.POST.get('next'))
			else:
				return redirect('animation')
	else:
		form = AuthenticationForm()
	return render(request,'login.html',{'form':form})


def logout_view(request):
	logout(request)
	return redirect("home")
