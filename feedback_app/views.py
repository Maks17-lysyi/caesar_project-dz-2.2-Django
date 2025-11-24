from django.shortcuts import render, redirect

feedback_list = []

def feedback_view(request):
    message = None
    if request.method == "POST":
        name = request.POST.get("name", "").strip()
        rating_raw = request.POST.get("rating", "").strip()

        if not name or not rating_raw:
            message = "Заповніть усі поля"
        else:
            try:
                rating = int(rating_raw)
                if rating < 1 or rating > 5:
                    message = "Оцінка має бути від 1 до 5"
                else:
                    feedback_list.append({"name": name, "rating": rating})
                    return redirect("feedback")
            except ValueError:
                message = "Оцінка має бути цілим числом від 1 до 5"
    return render(request, "feedback_app/feedback.html", {"message": message})

def rating_view(request):
    counts = {i: 0 for i in range(1, 6)}
    total = 0
    for fb in feedback_list:
        counts[fb["rating"]] += 1
        total += fb["rating"]
    total_feedbacks = len(feedback_list)
    average = round(total / total_feedbacks, 2) if total_feedbacks > 0 else 0
    return render(request, "feedback_app/rating.html", {"counts": counts, "average": average, "total_feedbacks": total_feedbacks})
