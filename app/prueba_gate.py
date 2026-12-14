def evaluar(request):
    resultado = eval(request.args.get("x"))
    return resultado
