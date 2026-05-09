import json

from django.http import JsonResponse, HttpResponseNotAllowed, HttpResponseBadRequest
from django.views.decorators.csrf import csrf_exempt

from .tasks import delayed_print, fake_send_email


@csrf_exempt
def start_tasks(request):
	if request.method != 'POST':
		return HttpResponseNotAllowed(['POST'])

	try:
		payload = json.loads(request.body)
	except Exception:
		return HttpResponseBadRequest('Invalid JSON')

	text = payload.get('text')
	email = payload.get('email')

	if text:
		delayed_print.delay(text)

	if email:
		fake_send_email.delay(email)

	return JsonResponse({"message": "Task started successfully"})
