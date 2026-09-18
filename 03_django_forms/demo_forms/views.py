from django.shortcuts import redirect, render
from django.contrib import messages
from .forms import StudentRegistration


def showformdata(request):
    if request.method == 'POST':
        fm = StudentRegistration(request.POST)

        if fm.is_valid():
            fm.save()

            messages.success(
                request,
                'Registration completed successfully.'
            )

            return redirect('register')

        messages.error(request, 'Please correct the errors.')

    else:
        fm = StudentRegistration()
        messages.error(request, 'Please correct the errors.')

    return render(
        request,
        'demo_forms/userregistration.html',
        {'form': fm}
    )
