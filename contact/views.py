from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import ContactForm
from django.views.generic import CreateView
from .models import ContactMessage
from django.urls import reverse_lazy

# def contact(request):
#     if request.method == "POST":
#         form = ContactForm(request.POST)

#         if form.is_valid():
#             message = form.save()

#         messages.success(
#             request,
#             "Your message has been sent successfully!"
#         )
#         return redirect("contact")
#     else:
#         form = ContactForm()

#     return render(
#         request,
#         "contact.html",
#         {"form": form}
#     )

class ContactCreateView(CreateView):
    model = ContactMessage
    form_class = ContactForm
    template_name = 'contact.html'
#     fields = '__all__'
    success_url = reverse_lazy('contact')
    def form_valid(self, form):
        response = super().form_valid(form)
        messages.success(self.request, "Your message has been sent successfully!")
        return response
    