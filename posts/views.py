from django.shortcuts import render,redirect
from django.http import HttpResponse,HttpRequest
from .forms import Postcreationform
from .models import Post
from django.contrib.auth.decorators import login_required
from django.views import View
from django.utils.decorators import method_decorator
from django.core.paginator import Paginator

# Create your views here.
# def index(request:HttpRequest):
#     posts = Post.objects.all()
#     context = {
        
#         "posts":posts
     
#     }
#     return render(request,'index.html',context)

class HomePage(View):
    template_name = "index.html"
    def get(self,request):
        posts = Post.objects.all()

        paginator = Paginator(posts,3)

        page_number = request.GET.get('page')


        page_obj = paginator.get_page(page_number)

        context = {
        
            "posts":page_obj    

        }
        return render(request,self.template_name,context)







# def about(request):
#     context={
#         "title":"About Page"
#     }
#     return render(request,'about.html',context)

class AboutPage(View):
    template_name = "about.html"
    

def services(request):
    context={
        "title":"services page"
    }
    return render(request,'services.html',context)

def greet(request:HttpRequest):
    name = request.GET.get("name") or "World"
    return HttpResponse(f"Hello {name}")

def return_all_posts(request:HttpRequest):
    return HttpResponse(str(posts))


def return_one_post(request:HttpRequest,post_id):
    for post in posts:
        if post["id"]==post_id:
            return HttpResponse(str(post))
        
    return HttpResponse("Not Found")

# @login_required
# def create_post(request):
#     form = Postcreationform()

#     if request.method == "POST":
#         # data = request.POST
#         # title = data["title"]
#         # content = data["content"]
#         # author = data["author"]

#         # new_post = Post(
#         #     title=title,
#         #     content=content,
#         #     author = author
#         # )
#         # new_post.save()

#         form = Postcreationform(request.POST,request.FILES)

#         if form.is_valid():
#             form.save()

#         return redirect('posts_home')
        
#     context = {
#         "form":form
#     }
    
#     return render(request,'createpost.html',context)



@method_decorator(login_required,name='dispatch')
class CreatePostView(View):
    template_name = 'createpost.html'
    form_class = Postcreationform
    initial_values = {"key":"value"}


    def get(self,request):
        form = self.form_class(initial=self.initial_values)
        context = {
            "form":form
        }
        return render(request,'createpost.html',context)

    def post(self,request):
        form = self.form_class(request.POST,request.FILES)

        if form.is_valid():
            form.save()

        return redirect('posts_home')






def post_details(request,post_id):
    post = Post.objects.get(pk=post_id)


    context = {'post':post}
    return render(request,'post_detail.html',context)


def update_post(request,post_id):
    context = {}
    return render(request,'update.html',post_id)


