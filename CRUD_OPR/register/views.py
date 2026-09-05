from django.contrib import messages
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from django.views import View
from .forms import StudentRegistration
from .models import User

class AddShowView(View):
    template_name = 'register/addandshow.html'

    def get(self, request):
        form = StudentRegistration()
        query = request.GET.get('q', '').strip()
        students = self.get_students(query)
        return render(request, self.template_name, self.context_data(form, students, query))

    def post(self, request):
        form = StudentRegistration(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Student record added successfully.')
            return redirect('addandshow')

        query = request.GET.get('q', '').strip()
        students = self.get_students(query)
        return render(request, self.template_name, self.context_data(form, students, query))

    @staticmethod
    def get_students(query):
        if query:
            return User.objects.filter(
                Q(name__icontains=query) | Q(email__icontains=query)
            )
        return User.objects.all()

    @staticmethod
    def context_data(form, students, query):
        return {
            'form': form,
            'stu': students,
            'query': query,
            'total_students': students.count(),
        }


class UpdateDataView(View):
    template_name = 'register/updatestudent.html'

    def get(self, request, id):
        student = get_object_or_404(User, pk=id)
        form = StudentRegistration(instance=student)
        return render(request, self.template_name, {'form': form})

    def post(self, request, id):
        student = get_object_or_404(User, pk=id)
        form = StudentRegistration(request.POST, instance=student)
        if form.is_valid():
            form.save()
            messages.success(request, 'Student record updated successfully.')
            return redirect('addandshow')

        return render(request, self.template_name, {'form': form})


class DeleteDataView(View):
    def post(self, request, id):
        student = get_object_or_404(User, pk=id)
        student.delete()
        messages.success(request, 'Student record deleted successfully.')
        return redirect('addandshow')
