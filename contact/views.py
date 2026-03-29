from django.shortcuts import render, redirect
from django.urls import reverse
from .forms import ContactForm
from django.core.mail import EmailMessage

# Create your views here.
def contact(request):
    contact_form = ContactForm()

    if request.method == 'POST':
        contact_form= ContactForm(data = request.POST)
        if contact_form.is_valid():
            name = request.POST.get('name', '')
            email = request.POST.get('email', '')
            content = request.POST.get('content', '')
            ''' Enviamos el correo y redirecionamos '''
            email = EmailMessage(
                "La caffetiera: Nuevo mensaje de contacto"
                "De {} <{}>\n\nEscribió:\n\n{}".format(name, email,content ),
                "no-contestar@inbox.mailtrap.io",
                ['ivanfndz5@gmail.com'],
                reply_to =[email]

            )
            try:
                email.send()
                ''' todo ha saluido bien, redireccionamos con OK'''
                return redirect(reverse('contact')+ "?ok")
            except:
                # algo no ha salido bien
                return redirect(reverse('contact')+"?fail")


    return render(request, 'contact/contact.html', {'form': contact_form})
