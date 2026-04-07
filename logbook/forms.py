from django import forms
from .models import LogEntry, Comment, User, Attachment


from django.contrib.auth.forms import UserCreationForm as DjangoUserCreationForm

class CustomUserCreationForm(DjangoUserCreationForm):
    supervisor = forms.ModelChoiceField(
        queryset=User.objects.filter(role='supervisor'),
        required=False,
        label='Supervisor',
        help_text='Select your supervisor (students only).',
        widget=forms.Select(attrs={
            'class': 'form-select rounded-lg border p-2 focus:outline-none focus:ring-2 focus:ring-green-500',
        })
    )

    class Meta(DjangoUserCreationForm.Meta):
        model = User
        fields = ('username', 'password1', 'password2', 'supervisor')


class DateInput(forms.DateInput):
    input_type = "date"


class LogEntryForm(forms.ModelForm):
    class Meta:
        model = LogEntry
        fields = ['entry_date', 'week_number', 'description', 'skills_learned']
        widgets = {
            'entry_date': DateInput(attrs={
                'class': 'w-full rounded-lg border p-2 focus:outline-none focus:ring-2 focus:ring-green-500',
            }),
            'week_number': forms.NumberInput(attrs={
                'min': 1,
                'class': 'w-full rounded-lg border p-2 focus:outline-none focus:ring-2 focus:ring-green-500',
                'placeholder': 'e.g. 1–53',
            }),
            'description': forms.Textarea(attrs={
                'rows': 5,
                'class': 'w-full rounded-lg border p-2 focus:outline-none focus:ring-2 focus:ring-green-500',
                'placeholder': 'What did you do?',
            }),
            'skills_learned': forms.Textarea(attrs={
                'rows': 4,
                'class': 'w-full rounded-lg border p-2 focus:outline-none focus:ring-2 focus:ring-green-500',
                'placeholder': 'What skills did you learn?',
            }),
        }
        
class AttachmentForm(forms.ModelForm):
    class Meta:
        model = Attachment
        fields = ['file']
        widgets = {
            'file': forms.ClearableFileInput(attrs={
                'class': 'w-full rounded-lg border p-2 focus:outline-none focus:ring-2 focus:ring-green-500 bg-white',
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['file'].required = False


class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ['text']
        widgets = {
            'text': forms.Textarea(attrs={
                'rows': 3,
                'class': 'w-full rounded-lg border p-2 focus:outline-none focus:ring-2 focus:ring-green-500',
                'placeholder': 'Add a comment…',
            })
        }
