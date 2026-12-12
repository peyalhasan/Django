from django.shortcuts import render



def idea_list(request):

    ideas = [
        {
        "title": "Build a Personal Portfolio Website",
        "description": "A complete tutorial on building a modern developer portfolio using HTML, CSS, and JavaScript.",
        "status": "open",
        "votes": 24
        },
        {
        "title": "Learn Python for Beginners",
        "description": "A beginner-friendly Python programming series covering variables, loops, functions, and projects.",
        "status": "planned",
        "votes": 18
        },
        {
        "title": "Build a Django REST API",
        "description": "Learn how to build a REST API using Django REST Framework with authentication and database integration.",
        "status": "in_progress",
        "votes": 15
        }
    ]

    return render(request, 'ideas/index.html', {
        'ideas': ideas
    })