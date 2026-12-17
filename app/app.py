from fastapi import FastAPI, HTTPException
from app.schemas import PostCreate,PostResponse

app = FastAPI()

text_posts = {
    1: {
        "title": "Welcome to My Blog",
        "content": "This is my first post. I'm excited to start sharing my thoughts and experiences!",
    },
    2: {
        "title": "Learning Python",
        "content": "Today I learned about dictionaries, lists, and functions in Python. Practice makes perfect!",
    },
    3: {
        "title": "My Daily Routine",
        "content": "I usually start my day with a cup of coffee, check my tasks, and focus on learning something new.",
    },
    4: {
        "title": "Technology Is the Future",
        "content": "Technology is changing the world every day. Artificial intelligence and automation are becoming increasingly important.",
    },
    5: {
        "title": "A Productive Weekend",
        "content": "This weekend I decided to spend more time coding, reading books, and working on personal projects.",
    },
    6: {
        "title": "Why I Love Programming",
        "content": "Programming allows me to solve problems, build useful applications, and turn creative ideas into reality.",
    },
    7: {
        "title": "Exploring Backend Development",
        "content": "Backend development is fascinating because it involves APIs, databases, authentication, and server-side logic.",
    },
    8: {
        "title": "The Importance of Consistency",
        "content": "You don't have to make huge progress every day. Small improvements over time can lead to amazing results.",
    },
    9: {
        "title": "My Favorite Books",
        "content": "Reading books is a great way to explore different perspectives, improve vocabulary, and develop creativity.",
    },
    10: {
        "title": "Building My First API",
        "content": "I'm currently learning how to build APIs with Python. My goal is to understand how applications communicate with servers.",
    },
}


@app.get("/posts")
def get_all_posts(limit: int = None):
    if limit:
        return list(text_posts.values())[:limit]
    return text_posts


@app.get("/posts/{id}")
def get_post(id: int) -> list[PostResponse]:
    if id not in text_posts:
        raise HTTPException(status_code=404, detail="Post not found")
    return text_posts.get(id)


@app.post("/posts")
def create_post(post: PostCreate) -> PostResponse:
    new_post = {
        "title": post.title,
        "content": post.content,
    }
    text_posts[max(text_posts.keys()) + 1] = new_post
    return new_post