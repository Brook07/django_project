from django.shortcuts import render

def home(request):
    # Test data passed to home.html as a dictionary.
    context = {
        "profile": {
            "name": "Utsav",
            "image": "home/images/profile.jpeg",
        },
    }
    return render(request, "home/home.html", context)
