

from django.shortcuts import render

def cadastro(request):
    titulo = "Alunos cadastrados"
    alunos = [
        {'nome': 'Maria Silva',   'curso': 'TI', 'turma': 'A1'},
        {'nome': 'João Santos',   'curso': 'Adm', 'turma': 'B2'},
        {'nome': 'Ana Silva',  'curso': 'TI', 'turma': 'A1'},
        {'nome': 'Pedro Costa',   'curso': 'Contabilidade', 'turma': 'C1'},
        {'nome': 'Lucia Santos','curso': 'Adm', 'turma': 'B1'},
    ]

    context = {
        'alunos': alunos
    }

    return render(request, 'cadastro/lista_alunos.html', context)