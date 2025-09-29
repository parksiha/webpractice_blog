from django.shortcuts import render, redirect
from blog.models import Post, Comment

# Create your views here.
def post_list(request):

    posts = Post.objects.all()
    context = {
        "posts": posts
    }
    return render(request, "post_list.html", context)

def post_detail(request, post_id):
    post = Post.objects.get(id=post_id)
    if request.method == "POST":

        content = request.POST['content']
        comment = Comment.objects.create(post=post, content=content)

    # print("post_detail fn:", post_id)
    # SELECT * FROM blog_post WHERE id = post_id
    context = {
        "post": post
    }
    return render(request, "post_detail.html", context)

# post를 생성하고(post_add) --> url path 설정(/posts/add/
def post_add(request):
    # print(request.POST)
    if request.method == "POST":
        title = request.POST['title']
        content = request.POST['content']
        thumbnail = request.FILES['thumbnail']
        # print(title, content)

        post = Post.objects.create(title=title, content=content, thumbnail=thumbnail)
        return redirect(f"/posts/{post.id}/")

    else:
        return render(request, "post_add.html")
'''
#comment를 생성하자
def comment_add(request):
    # print(request.POST)
    if request.method == "POST":
        title = request.POST['title']
        content = request.POST['content']
        # print(title, content)

        post = Post.objects.create(title=title, content=content)
        return redirect(f"/posts/{post.id}/")

    else:
        return render(request, "post_add.html")
'''