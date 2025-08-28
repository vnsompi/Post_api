1️⃣ 404 Page not found

Message type :

Page not found (404)


Cause :

L’URL que tu appelles ne correspond pas à ce qui est défini dans urls.py.

Exemple : tu as /get_post/2 alors que le path est get-post/<int:post_id>/.

Comment éviter :

Vérifier que l’URL appelée correspond exactement à l’URL définie dans urls.py.

Faire attention aux underscores _ vs tirets -.

Toujours inclure le post_id pour les routes qui le nécessitent.

2️⃣ RuntimeError avec APPEND_SLASH

Message type :

You called this URL via PUT, but the URL doesn't end in a slash and you have APPEND_SLASH set


Cause :

Tu as appelé /update-post/2 (sans slash final) alors que ton URL est update-post/<int:post_id>/.

Django ne peut pas rediriger une requête PUT en ajoutant un slash.

Comment éviter :

Toujours mettre le / final dans les URLs.

Exemple correct : /update-post/2/

Option alternative (moins recommandée) : APPEND_SLASH = False dans settings.py.

3️⃣ JSON parse error

Message type :

JSON parse error - Extra data


Cause :

Le JSON envoyé dans le body est malformé :

Virgule en trop à la fin

Deux objets JSON collés

Comment éviter :

Toujours envoyer un seul objet JSON valide.

Vérifier les virgules et la syntaxe.

Définir Content-Type: application/json dans les requêtes PUT/POST.

4️⃣ AttributeError : vue introuvable

Message type :

module 'views' has no attribute 'UpdatePost'


Cause :

Nom de fonction dans views.py ne correspond pas à ce que tu mets dans urls.py.

Sensible à la casse : UpdatePost ≠ update_post.

Comment éviter :

Toujours utiliser la même casse et nommage pour tes vues.

Recommandation : utiliser snake_case (update_post, get_post, etc.).

5️⃣ NoneType / AssertionError

Message type :

Expected a Response, HttpResponse or StreamingHttpResponse but received NoneType


Cause :

La vue ne retourne rien (return manquant ou indentation incorrecte).

Exemples typiques :

return Response() uniquement dans un if, pas toujours exécuté.

Code avant try qui pourrait lever une exception non gérée.

Comment éviter :

Vérifier que tous les chemins d’exécution retournent un Response.

Bien placer le return Response(...) en dehors des conditions internes, après toutes les modifications.

Ne jamais faire post = Post.objects.get(...) en dehors du try.

6️⃣ Serializer / many=True

Message type :

Même si ça ne provoque pas d’erreur, utiliser many=True sur un objet unique peut donner des résultats incorrects.

Cause :

PostSerializer(post, many=True) alors que post est un seul objet.

Comment éviter :

many=True uniquement pour un queryset (liste de posts) : Post.objects.all().

Pour un seul objet : PostSerializer(post).

Résumé des bonnes pratiques pour l’avenir

Toujours vérifier l’URL exacte dans urls.py.

Utiliser le slash / final pour toutes les routes.

Respecter la casse et le snake_case pour les fonctions.

Toujours renvoyer un Response dans toutes les branches.

Vérifier que le JSON envoyé est valide.

Pour PUT/POST, utiliser le serializer avec is_valid() pour gérer validation et mise à jour proprement.

many=True uniquement pour les listes, jamais pour un objet unique.
