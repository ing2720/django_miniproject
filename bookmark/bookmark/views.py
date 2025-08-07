from django.http import HttpResponse
from django.shortcuts import render

from bookmark.models import Bookmark


def bookmark_list(request):
    bookmarks = Bookmark.objects.all()
    # SELECT * FROM bookmark

    context = {'bookmarks': bookmarks}
    return render(request, template_name= 'bookmark_list.html', context=context)

def bookmark_detail(request, pk):
    bookmark = Bookmark.objects.get(pk=pk)

    context = {'bookmark': bookmark}
    return render(request, template_name= 'bookmark_detail.html', context=context)