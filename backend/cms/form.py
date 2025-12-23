from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.models import User

class LoginForm(AuthenticationForm):
    username = forms.CharField(widget=forms.TextInput(attrs={
        'class': 'form-control',
        'placeholder': 'Username'
    }))
    password = forms.CharField(widget=forms.PasswordInput(attrs={
        'class': 'form-control',
        'placeholder': 'Password'
    }))

class CreateUserForm(UserCreationForm):
    ROLE_CHOICES = [
        ('admin', 'Administrator'),
        ('editor', 'Editor'),
    ]
    
    role = forms.ChoiceField(choices=ROLE_CHOICES, required=True)
    
    class Meta:
        model = User
        fields = ['username', 'email', 'first_name', 'last_name', 'role']
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields:
            self.fields[field].widget.attrs.update({'class': 'form-control'})

class HomepageForm(forms.Form):
    hero_title = forms.CharField(max_length=200, widget=forms.TextInput(attrs={'class': 'form-control'}))
    hero_subtitle = forms.CharField(max_length=300, widget=forms.Textarea(attrs={'class': 'form-control', 'rows': 2}))
    hero_image = forms.CharField(max_length=500, required=False, widget=forms.TextInput(attrs={'class': 'form-control'}))
    about_title = forms.CharField(max_length=200, widget=forms.TextInput(attrs={'class': 'form-control'}))
    about_content = forms.CharField(widget=forms.Textarea(attrs={'class': 'form-control', 'rows': 5}))
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['hero_image'].widget.attrs.update({'id': 'hero-image-url'})

class ServiceForm(forms.Form):
    title = forms.CharField(max_length=100, widget=forms.TextInput(attrs={'class': 'form-control'}))
    description = forms.CharField(widget=forms.Textarea(attrs={'class': 'form-control', 'rows': 4}))
    icon = forms.CharField(max_length=500, required=False, widget=forms.TextInput(attrs={'class': 'form-control'}))
    price_range = forms.CharField(max_length=50, widget=forms.TextInput(attrs={'class': 'form-control'}))
    features = forms.CharField(
        widget=forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'One feature per line'}),
        help_text="Enter each feature on a new line"
    )
    order = forms.IntegerField(widget=forms.NumberInput(attrs={'class': 'form-control'}))

class BlogPostForm(forms.Form):
    title = forms.CharField(max_length=200, widget=forms.TextInput(attrs={'class': 'form-control'}))
    slug = forms.SlugField(max_length=200, widget=forms.TextInput(attrs={'class': 'form-control'}))
    author = forms.CharField(max_length=100, widget=forms.TextInput(attrs={'class': 'form-control'}))
    content = forms.CharField(widget=forms.Textarea(attrs={'class': 'form-control', 'rows': 10}))
    excerpt = forms.CharField(widget=forms.Textarea(attrs={'class': 'form-control', 'rows': 3}))
    featured_image = forms.CharField(max_length=500, required=False, widget=forms.TextInput(attrs={'class': 'form-control'}))
    publish_date = forms.DateField(widget=forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}))
    tags = forms.CharField(max_length=300, required=False, widget=forms.TextInput(attrs={'class': 'form-control'}))
    meta_description = forms.CharField(max_length=300, required=False, widget=forms.Textarea(attrs={'class': 'form-control', 'rows': 2}))

class TestimonialForm(forms.Form):
    client_name = forms.CharField(max_length=100, widget=forms.TextInput(attrs={'class': 'form-control'}))
    client_company = forms.CharField(max_length=100, required=False, widget=forms.TextInput(attrs={'class': 'form-control'}))
    client_image = forms.CharField(max_length=500, required=False, widget=forms.TextInput(attrs={'class': 'form-control'}))
    content = forms.CharField(widget=forms.Textarea(attrs={'class': 'form-control', 'rows': 4}))
    rating = forms.IntegerField(min_value=1, max_value=5, widget=forms.NumberInput(attrs={'class': 'form-control'}))
    project = forms.CharField(max_length=100, required=False, widget=forms.TextInput(attrs={'class': 'form-control'}))

class ImageUploadForm(forms.Form):
    image = forms.ImageField(widget=forms.FileInput(attrs={'class': 'form-control'}))
    folder = forms.CharField(max_length=100, initial="onvara_portfolio", widget=forms.TextInput(attrs={'class': 'form-control'}))