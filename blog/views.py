from django.http import HttpResponse
from django.shortcuts import render
from django.shortcuts import render
from .models import Post  # ← Model ni import qilamiz
from django.shortcuts import render, redirect
from .models import Post
from .forms import PostForma

from django.contrib import messages

from django.contrib.auth import login
from .forms import RoyxatdanOtishForma
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.shortcuts import get_object_or_404, render

from .models import Post, Izoh
from .forms import IzohForma
from django.http import JsonResponse
from django.shortcuts import get_object_or_404
from .models import Post


from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect
from django.db.models import Q
from django.shortcuts import render
from .models import Post  # Ozgartiring: o'zingizning modelingiz nomi
from django.contrib import messages
from django.contrib.auth import update_session_auth_hash
from django.contrib.auth.forms import PasswordChangeForm
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect

from django.contrib.auth import update_session_auth_hash
from django.contrib.auth.forms import PasswordChangeForm


@login_required
def parol_ozgartirish(request):
    if request.method == "POST":
        form = PasswordChangeForm(user=request.user, data=request.POST)
        if form.is_valid():
            user = form.save()
            update_session_auth_hash(request, user)  # Tizimdan chiqib ketmaslik uchun
            messages.success(request, "Parolingiz muvaffaqiyatli o'zgartirildi!")
            return redirect("parol_ozgartirish")
        else:
            messages.error(
                request, "Iltimos, kiritilgan ma'lumotlarni tekshiring."
            )
    else:
        form = PasswordChangeForm(user=request.user)

    return render(request, "blog/parol_ozgartirish.html", {"form": form})




@login_required
def like_post(request, pk):
    post = get_object_or_404(Post, pk=pk)

    if request.user in post.likes.all():
        post.likes.remove(request.user)
    else:
        post.likes.add(request.user)

    return redirect('bosh_sahifa')

@login_required
def izoh_qoshish(request, post_id):
    post = get_object_or_404(Post, id=post_id)

    if request.method == 'POST':
        forma = IzohForma(request.POST)

        if forma.is_valid():
            izoh = forma.save(commit=False)
            izoh.post = post
            izoh.muallif = request.user
            izoh.save()

            return redirect('post_batafsil', post_id=post.id)

    else:
        forma = IzohForma()

    return render(
        request,
        'blog/post_batafsil.html',
        {
            'post': post,
            'forma': forma
        }
    )
def profil(request, username):
    user = get_object_or_404(User, username=username)

    postlar = user.postlar.all().order_by('-yaratilgan_sana')

    jami_postlar = postlar.count()

    birinchi_post = postlar.order_by('yaratilgan_sana').first()

    context = {
        'user': user,
        'postlar': postlar,
        'jami_postlar': jami_postlar,
        'birinchi_post': birinchi_post,
    }

    return render(request, 'blog/profil.html', context)
def kirish(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            messages.success(request, f'✅ Xush kelibsiz, {user.username}!')
            return redirect('bosh_sahifa')
        else:
            messages.error(request, '❌ Noto\'g\'ri foydalanuvchi nomi yoki parol!')

    return render(request, 'blog/kirish.html')


def chiqish(request):
    logout(request)
    messages.info(request, '👋 Xayr! Tez orada qaytib keling!')
    return redirect('bosh_sahifa')
def royxatdan_otish(request):
    if request.method == 'POST':
        forma = RoyxatdanOtishForma(request.POST)
        if forma.is_valid():
            user = forma.save()
            login(request, user)
            messages.success(request, f'✅ Xush kelibsiz, {user.username}!')
            return redirect('bosh_sahifa')
    else:
        forma = RoyxatdanOtishForma()

    return render(request, 'blog/royxatdan_otish.html', {'forma': forma})

@login_required
def post_yaratish(request):
    if request.method == 'POST':
        forma = PostForma(request.POST)
        if forma.is_valid():
            post = forma.save(commit=False)
            post.muallif = request.user  # Avtomatik!
            post.save()
            messages.success(request, '✅ Post yaratildi!')
            return redirect('bosh_sahifa')
    else:
        forma = PostForma()

    return render(request, 'blog/post_yaratish.html', {'forma': forma})
def bosh_sahifa(request):
    # Faqat nashr etilgan postlar
    postlar = Post.objects.filter(nashr_etilgan=True)

    context = {'postlar': postlar}
    return render(request, 'blog/bosh.html', context)
def biz_haqimizda(request):  # ← Yangi
    return render(request, 'blog/biz_haqimizda.html')

def aloqa(request):
    return render(request, 'blog/aloqa.html')
from django.shortcuts import render, get_object_or_404
from .models import Post

def post_batafsil(request, post_id):
    post = get_object_or_404(Post, id=post_id)

    # Ko'rildi sonini oshiramiz
    post.korildi += 1
    post.save()

    context = {'post': post}
    return render(request, 'blog/post_batafsil.html', context)


def ommabop_postlar(request):
    postlar = Post.objects.filter(
        nashr_etilgan=True
    ).order_by('-korildi')[:5]  # Eng ko'p ko'rilgan 5 ta

    context = {'postlar': postlar}
    return render(request, 'blog/ommabop.html', context)

@login_required
def post_tahrirlash(request, post_id):
    post = get_object_or_404(Post, id=post_id)

    # Faqat muallif tahrirlay oladi
    if post.muallif != request.user:
        messages.error(request, '❌ Siz faqat o\'z postingizni tahrirlashingiz mumkin!')
        return redirect('post_batafsil', post_id=post.id)

    if request.method == 'POST':
        forma = PostForma(request.POST, instance=post)
        if forma.is_valid():
            forma.save()
            messages.success(request, '✅ Post yangilandi!')
            return redirect('post_batafsil', post_id=post.id)
    else:
        forma = PostForma(instance=post)

    context = {'forma': forma, 'post': post}
    return render(request, 'blog/post_tahrirlash.html', context)

def post_ochirish(request, post_id):
    post = get_object_or_404(Post, id=post_id)

    if request.method == 'POST':
        post.delete()
        messages.success(request, '✅ Post o\'chirildi!')
        return redirect('bosh_sahifa')

    return render(request, 'blog/post_ochirish.html', {'post': post})