import json

from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt

from .models import Filme


def filme_para_dict(filme):
    return {
        "id": filme.id,
        "titulo": filme.titulo,
        "diretor": filme.diretor,
        "ano": filme.ano,
        "assistido": filme.assistido,
    }


def ano_valido(valor):
    # bool é subclasse de int em Python, então é excluído de propósito
    return isinstance(valor, int) and not isinstance(valor, bool)


@csrf_exempt
def filmes(request):
    if request.method == "GET":
        lista = []
        for filme in Filme.objects.all().order_by("titulo"):
            lista.append(filme_para_dict(filme))
        return JsonResponse({"filmes": lista})

    if request.method == "POST":
        try:
            dados = json.loads(request.body)
        except json.JSONDecodeError:
            return JsonResponse({"erro": "JSON inválido."}, status=400)
        if not isinstance(dados, dict):
            return JsonResponse({"erro": "JSON inválido."}, status=400)

        for campo in ["titulo", "diretor", "ano"]:
            if not dados.get(campo):
                return JsonResponse(
                    {"erro": f"O campo {campo} é obrigatório."}, status=400
                )
        if not ano_valido(dados["ano"]):
            return JsonResponse({"erro": "O campo ano deve ser um número."}, status=400)

        filme = Filme.objects.create(
            titulo=dados["titulo"],
            diretor=dados["diretor"],
            ano=dados["ano"],
        )
        return JsonResponse(filme_para_dict(filme), status=201)

    return JsonResponse({"erro": "Método não permitido."}, status=405)


@csrf_exempt
def filme_detalhe(request, id):
    try:
        filme = Filme.objects.get(id=id)
    except Filme.DoesNotExist:
        return JsonResponse({"erro": "Filme não encontrado."}, status=404)

    if request.method == "GET":
        return JsonResponse(filme_para_dict(filme))

    if request.method == "PUT":
        try:
            dados = json.loads(request.body)
        except json.JSONDecodeError:
            return JsonResponse({"erro": "JSON inválido."}, status=400)
        if not isinstance(dados, dict):
            return JsonResponse({"erro": "JSON inválido."}, status=400)

        if "ano" in dados and not ano_valido(dados["ano"]):
            return JsonResponse({"erro": "O campo ano deve ser um número."}, status=400)
        for campo in ["titulo", "diretor"]:
            if campo in dados and not dados[campo]:
                return JsonResponse(
                    {"erro": f"O campo {campo} não pode ficar vazio."}, status=400
                )
        if "assistido" in dados and not isinstance(dados["assistido"], bool):
            return JsonResponse(
                {"erro": "O campo assistido deve ser true ou false."}, status=400
            )

        filme.titulo = dados.get("titulo", filme.titulo)
        filme.diretor = dados.get("diretor", filme.diretor)
        filme.ano = dados.get("ano", filme.ano)
        filme.assistido = dados.get("assistido", filme.assistido)
        filme.save()
        return JsonResponse(filme_para_dict(filme))

    if request.method == "DELETE":
        filme.delete()
        return HttpResponse(status=204)

    return JsonResponse({"erro": "Método não permitido."}, status=405)


def pagina(request):
    return render(request, "filmes/index.html")
