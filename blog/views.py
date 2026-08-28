from django.http import HttpResponse
from django.shortcuts import render
def bosh_sahifa(request):
    postlar = [
        {
            'id': 1,
            'sarlavha': 'Django o\'rganish',
            'matn': 'Django - bu ajoyib web framework. U bilan tez va oson dastur yozish mumkin.',
            'muallif': 'Ahmad Valiyev',
            'sana': '2024-01-15'
        },
        {
            'id': 2,
            'sarlavha': 'Python maslahatlar',
            'matn': 'Python da clean code yozish uchun PEP 8 ga amal qiling.',
            'muallif': 'Dilnoza Karimova',
            'sana': '2024-01-14'
        },
        {
            'id': 3,
            'sarlavha': 'Web dizayn asoslari',
            'matn': 'Yaxshi web dizayn uchun CSS Flexbox va Grid o\'rganing.',
            'muallif': 'Bobur Toshmatov',
            'sana': '2024-01-13'
        }
    ]

    context = {'postlar': postlar}
    return render(request, 'blog/bosh.html', context)
def biz_haqimizda(request):  # ← Yangi
    return render(request, 'blog/biz_haqimizda.html')

def aloqa(request):
    return render(request, 'blog/aloqa.html')

def portfolio(request):
    return render(request, 'blog/portfolio.html')

def kitoblar(request):
    kitoblar = [
        {'nom': 'Python Crash Course', 'muallif': 'Eric Matthes'},
        {'nom': 'Clean Code', 'muallif': 'Robert Martin'},
        # Yana 3 ta kitob qo'shing
    ]
    return render(request, 'blog/kitoblar.html', {'kitoblar': kitoblar})