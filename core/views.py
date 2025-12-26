from django.shortcuts import render
from django.shortcuts import get_object_or_404
from .models import Post
# Create your views here.


def post_list(request):
    post=Post.objects.order_by('-posted_at')
    return render(request,'blog/post_list.html',{'post':post})

def post_detail(request, pk):
    post = get_object_or_404(Post, pk=pk)
    return render(request, 'blog/post_detail.html', {'post': post})