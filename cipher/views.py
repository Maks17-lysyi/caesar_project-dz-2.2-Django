from django.http import HttpResponse, HttpResponseBadRequest

def index(request):
    return HttpResponse(
        "Caesar cipher service. Використовуйте /caesar/?text=<text>&shift=<shift>",
        content_type="text/plain; charset=utf-8"
    )

def caesar_shift_char(ch: str, shift: int) -> str:
    if 'a' <= ch <= 'z':
        base = ord('a')
        return chr((ord(ch) - base + shift) % 26 + base)
    if 'A' <= ch <= 'Z':
        base = ord('A')
        return chr((ord(ch) - base + shift) % 26 + base)
    return ch

def caesar_view(request):
    text = request.GET.get('text')
    shift_param = request.GET.get('shift')

    if text is None or shift_param is None:
        return HttpResponseBadRequest(
            "Параметри 'text' і 'shift' обов'язкові. Приклад: /caesar/?text=Hello&shift=3"
        )

    try:
        shift = int(shift_param)
    except ValueError:
        return HttpResponseBadRequest("Параметр 'shift' має бути цілим числом.")

    shift = shift % 26
    cipher_text = ''.join(caesar_shift_char(ch, shift) for ch in text)
    return HttpResponse(f"Зашифрований текст: {cipher_text}", content_type="text/plain; charset=utf-8")
