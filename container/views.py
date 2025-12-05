from django.http import JsonResponse
from django.shortcuts import render

def max_water_bruteforce(height):
    max_area = 0

    for l in range(len(height)):
        for r in range(l + 1, len(height)):
            h = min(height[l], height[r])
            w = r - l
            area = h * w
            max_area = max(max_area, area)

    return max_area


def container_view(request):
    heights_str = request.GET.get("height")

    if not heights_str:
        return render(request, "container_form.html")

    try:
        heights = list(map(int, heights_str.split(",")))
    except:
        return JsonResponse({"error": "Invalid data format"}, status=400)

    result = max_water_bruteforce(heights)

    return JsonResponse({
        "heights": heights,
        "max_water": result
    })
