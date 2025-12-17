import json

def create_persona_json():
    print("=== OSINT Persona Data Entry ===")

    # Basic profile details
    username = input("Username: ")
    full_name = input("Full Name: ")
    platform = input("Platform (Facebook/Twitter/...): ")
    bio = input("Bio/About: ")
    location = input("Location: ")
    email = input("Public Email (if any): ")
    phone = input("Public Phone (if any): ")

    # Links
    links = []
    print("\nEnter profile links (website, GitHub, etc.). Type 'done' to finish:")
    while True:
        link = input("Link: ")
        if link.lower() == "done":
            break
        links.append(link)

    # Stats
    followers = input("Followers Count: ")
    following = input("Following Count: ")

    # Posts
    posts = []
    print("\nEnter posts (5–8 recommended). Type 'done' to finish:")
    while True:
        text = input("Post Text: ")
        if text.lower() == "done":
            break

        timestamp = input("Timestamp (YYYY-MM-DD or leave blank): ")
        keywords = input("Keywords (comma separated): ").split(",")

        posts.append({
            "text": text,
            "timestamp": timestamp,
            "keywords": [k.strip() for k in keywords if k.strip()]
        })

    # Comments
    comments = []
    print("\nEnter comments (3–4 recommended). Type 'done' to finish:")
    while True:
        text = input("Comment Text: ")
        if text.lower() == "done":
            break

        timestamp = input("Timestamp (YYYY-MM-DD or leave blank): ")
        keywords = input("Keywords (comma separated): ").split(",")

        comments.append({
            "text": text,
            "timestamp": timestamp,
            "keywords": [k.strip() for k in keywords if k.strip()]
        })

    # Final JSON structure
    persona_data = {
        "username": username,
        "full_name": full_name,
        "platform": platform,
        "bio": bio,
        "location": location,
        "public_email": email,
        "public_phone": phone,
        "links": links,
        "stats": {
            "followers": followers,
            "following": following
        },
        "posts": posts,
        "comments": comments
    }

    # Save file
    filename = f"{username}_persona.json"
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(persona_data, f, indent=4, ensure_ascii=False)

    print(f"\nJSON file created successfully: {filename}")


if __name__ == "__main__":
    create_persona_json()
