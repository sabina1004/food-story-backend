from django.shortcuts import render, redirect
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings
from .forms import ContactForm


def contact(request):
    if request.method == "POST":
        form = ContactForm(request.POST)

        if form.is_valid():
            message = form.save()

        send_mail(
            subject=f"New Contact Message: {message.subject}",
            message=(
                f"Name: {message.name}\n"
                f"Email: {message.email}\n"
                f"Message: {message.message}"
            ),
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[settings.CONTACT_EMAIL],
            fail_silently=False,
        )

        messages.success(
            request,
            "Your message has been sent successfully!"
        )
        return redirect("contact")
    else:
        form = ContactForm()

    return render(
        request,
        "contact.html",
        {"form": form}
    )


