from django.shortcuts import render

def analizador(request):
    datos = None
    numeros_ingresados = ''

    if request.method == 'POST':
        entrada = request.POST.get('numeros', '')
        numeros_ingresados = entrada
        try:
            lista = [int(n.strip()) for n in entrada.split('-') if n.strip()]

            # Funciones de orden superior
            pares    = list(filter(lambda n: n % 2 == 0, lista))
            impares  = list(filter(lambda n: n % 2 != 0, lista))
            cuadrados = list(map(lambda n: n ** 2, lista))
            mayores_a_5 = list(filter(lambda n: n > 5, lista))

            datos = {
                'suma':         sum(lista),
                'promedio':     sum(lista) / len(lista),
                'mayor':        max(lista),
                'menor':        min(lista),
                'pares':        pares,
                'impares':      impares,
                'cuadrados':    cuadrados,
                'ordenados': sorted(lista), 
            }
        except (ValueError, ZeroDivisionError):
            datos = {'error': 'Ingresa solo números separados por guiones'}

    return render(request, 'numeros/analizador.html', {
        'datos': datos,
        'numeros_ingresados': numeros_ingresados,
    }) 