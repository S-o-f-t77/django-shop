from django.shortcuts import render
from django.views.generic import FormView

from contacts.forms import ContactModelForm
#
#
# def contact_view(request):
#     if request.method == "POST":
#         form = ContactModelForm(request.POST)
#
#         if form.is_valid():
#             return redirect('contacts:contact')
#
#     else:
#         form = ContactModelForm()
#
#     context = {
#         'form': form,
#     }
#
#     return render(request, 'contact.html', context)


class ContactFormView(FormView):
    template_name = 'contact.html'
    form_class = ContactModelForm

    def form_valid(self, form):
        form.save()
        return super().form_valid(form)

    def get_success_url(self):
        return reverse('contacts:contact')