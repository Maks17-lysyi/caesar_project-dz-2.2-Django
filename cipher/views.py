from django.shortcuts import render, redirect
from django.http import HttpResponse

# Глобальна змінна для результату
caesar_result = ""

def caesar_view(request):
    global caesar_result
    if request.method == "POST":
        text = request.POST.get("text", "")
        shift_raw = request.POST.get("shift", "0")
        try:
            shift = int(shift_raw)
        except ValueError:
            return HttpResponse("Помилка: зсув має бути числом.")

        result = ""
        for char in text:
            if char.isupper():
                result += chr((ord(char) - 65 + shift) % 26 + 65)
            elif char.islower():
                result += chr((ord(char) - 97 + shift) % 26 + 97)
            else:
                result += char
        caesar_result = result
        return redirect("caesar_result")
    return render(request, "cipher/form.html")

def caesar_result_view(request):
    global caesar_result
    return HttpResponse(f"Зашифрований текст: {caesar_result}")
