from django import forms

from .models import Task


class TaskForm(forms.ModelForm):
	def __init__(self, *args, **kwargs):
		super().__init__(*args, **kwargs)
		for field in self.fields.values():
			field.widget.attrs['class'] = 'form-control'

	class Meta:
		model = Task
		fields = [
			'title',
			'description',
			'due_date',
			'priority',
			'status',
		]
		widgets = {
			'description': forms.Textarea(attrs={'rows': 4}),
			'due_date': forms.DateInput(attrs={'type': 'date'}),
		}
