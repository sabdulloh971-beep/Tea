from django.shortcuts import render, get_object_or_404
from django.db.models import Q
from django.shortcuts import redirect
from blog.forms import  CommentsForm
from blog.models import Home,Home1,Home2,Home3,Home4,Home5
from django.views.generic.edit import CreateView, UpdateView, DeleteView

# Create your views here.
def index(request):
    home = Home.objects.all()
    home1 = Home1.objects.all()
    home2 = Home2.objects.all()
    home3 = Home3.objects.all()
    home4 = Home4.objects.all()
    home5 = Home5.objects.all()
    context = {
        'home': home,
        'home1': home1,
        'home2': home2,
        'home3': home3,
        'home4': home4,
        'home5': home5,
    }
    return render(request, 'index.html', context=context)

def electronic(request):
    return render(request, 'electronic.html')

def fashion(request):
    return render(request, 'fashion.html')

def jewellery(request):
    return render(request, 'jewellery.html')


def index_detel(request,id):
    text = get_object_or_404(Home5, id=id)
    comments = text.comments.all().order_by('-created_at')
    user = request.user

    # Comment qo‘shish
    if request.method == "POST":
        form = CommentsForm(request.POST)
        if form.is_valid():
            new_comment = form.save(commit=False)
            new_comment.home = text   # yoki new_comment.post = text
            new_comment.user = user
            new_comment.save()
            return redirect('detel', id=id)
    else:
        form = CommentsForm()

    context = {
        'detel': text,
        'form': form,
        'comments': comments,
    }

    return render(request, "detel.html", context=context)



class HomeCreateView(CreateView):
    model = Home
    template_name = 'home_create.html'
    fields = '__all__'
    success_url = "/"

class HomeUpdateView(UpdateView):
    model = Home
    template_name = 'home_update.html'
    fields = '__all__'
    success_url = "/"
    pk_url_kwarg = 'id'

class HomeDeleteView(DeleteView):
    model = Home
    template_name = 'home_delete.html'
    success_url = "/"
    pk_url_kwarg = 'id'


def search(request):
    query = request.GET.get('q')
    if query:
        results = Home.objects.filter(
            Q(nomi__icontains=query) |
            Q(text__icontains=query)
        ).distinct()


    else :
        results = []

    return render(request, "search.html", {
        "results": results,
        "query": query,
     })

