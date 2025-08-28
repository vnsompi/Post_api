from turtle import title
from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.decorators import api_view
from .models import Post
from .serializers import PostSerializer

# Create your views here.

# here we create different views for our API or usely called endpoints

@api_view(['GET'])
def index(request):

    return Response({"success": "this is the index endpoint"})


@api_view(['GET'])
def GetAllPosts(request):
    get_posts = Post.objects.all() # cette fonction prend tout les champs de la base de donne concernant le Post
# dans cette fonction cela va envoyer un message d'erreur  par ce que nous essayons de retourner un queryset directement
# il faut le serializer avant de le retourner
    serializer = PostSerializer(get_posts, many=True)
    # et celui ci permet de transformer les instances de Post en données JSON

    return Response(serializer.data)

@api_view(['POST', 'GET'])
def CreatePost(request):
    data = request.data
    serializer = PostSerializer(data=data) # ici nous verifions si les donnees sont valides
    if serializer.is_valid():
        serializer.save()
        return Response({"success": "Post created successfully"}, status=201)
    return Response(serializer.errors, status=400)

# our delete function 
@api_view(['DELETE'])
def DeletePost(request, post_id):
    post_id = request.data.get('post_id', post_id)
    try:
        post = Post.objects.filter(id=post_id) # ici cela veut dire que nous allons supprimer le post en fonction de son id
        post.delete()
        return Response({"success": "Post deleted successfully"}, status=204)
    except Post.DoesNotExist:
        # que cela veut dire : nous allons essayer de supprimer un post qui n'existe pas
        return Response({"error": "Post not found"}, status=404)
    # ici nous allons essayer de supprimer un post qui n'existe pas


@api_view(['GET'])
def GetPost(request, post_id):
    try:
        post = Post.objects.get(id=post_id) # ici cela veut dire que nous allons supprimer le post en fonction de son id
        serializer = PostSerializer(post)
        return Response(serializer.data)
    except Post.DoesNotExist:
        # que cela veut dire : nous allons essayer de supprimer un post qui n'existe pas
        return Response({"error": "Post not found, Maybe it was deleted?"}, status=404)



# if you want to update the post

@api_view(['PUT'])
def update_post(request, post_id):
    get_new_title = request.data.get('new_title')
    get_new_content = request.data.get('new_content')

    try:
        post = Post.objects.get(id=post_id)  # on récupère le post

        if get_new_title:
            post.title = get_new_title
        if get_new_content:
            post.content = get_new_content

        post.save()  # on sauvegarde toujours après modification

        # Retourner le post modifié
        return Response({
            "id": post.id,
            "title": post.title,
            "content": post.content
        }, status=200)

    except Post.DoesNotExist:
        return Response({"error": "Post not found, Maybe it was deleted?"}, status=404)
