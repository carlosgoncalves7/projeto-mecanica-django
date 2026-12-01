from django.urls import path
from . import views

urlpatterns = [
    path('', views.IndexView.as_view(), name="index"),
    # URL para APIs
    path("api/veiculos/", views.filtros_veiculo, name="buscar_veiculo"),
    path('dashboard',views.Dash.as_view(),name="dashboard"),
    #  URL de clientes
    path('clientes',views.ClienteView.as_view(),name="clientes"),
    path('clientes/cadastrar', views.ClienteCreateView.as_view(), name="cadastrar_cliente"),
    path('clientes/<int:pk>/editar', views.ClienteUpdateView.as_view(), name="editar_cliente"),
    # URL de mecanicos
    path('mecanicos/',views.MecanicosView.as_view(),name="mecanicos"),
    path('mecanicos/cadastrar',views.MecanicosCreateView.as_view(), name="cadastrar_mecanico"),
    path('mecanicos/<int:pk>/editar', views.MecanicoUpdateView.as_view(), name='editar_mecanico'),
    # URL de veiculos
    # as_view() : consegue saber que tipo de método chamar da classe com base no tipo da requisição vindo do front-end
    path('veiculos/', views.VeiculoView.as_view(), name='veiculos'),
    path('cadastrar/veiculo', views.VeiculoCreateView.as_view(), name="cadastrar_veiculo"),
    path('veiculos/<str:pk>/editar', views.VeiculoUpdateView.as_view(), name="editar_veiculo"),
    # URL de peças
    path('pecas',views.PecasView.as_view(),name="pecas"),
    path('pecas/cadastrar',views.PecaCreateView.as_view(), name="cadastrar_peca"),
    path('pecas/<int:pk>/editar',views.PecaUpdateView.as_view(), name="editar_peca"),

    # URL de orçamentos
    path('orcamentos',views.OrcamentoView.as_view(),name="orcamentos"),
    path('orcamentos/cadastrar',views.OrcamentoView.as_view(),name="cadastrar_orcamento"),
    path('orcamentos/<int:pk>/editar', views.OrcamentoUpdateView.as_view(),name="editar_orcamento"),
]