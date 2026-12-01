from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('', views.IndexView.as_view(), name="index"),
    # Rota de Login apontando para o seu template personalizado
    path('login/',auth_views.LoginView.as_view(template_name="registration/login.html"), name="login"),
    path('logout', auth_views.LogoutView.as_view(), name="logout"),
    # URL para APIs
    path("api/veiculos/", views.filtros_veiculo, name="buscar_veiculo"),
    path("api/clientes/", views.filtros_cliente, name="buscar_cliente"),
    path("api/mecanico/", views.filtros_Mecanico, name="buscar_mecanico"),
    path("api/peca/", views.filtros_Peca, name="buscar_peca"),
    path("api/orcamento/", views.filtros_Orcamento, name="buscar_orcamento"),
    path('dashboard/',views.Dash.as_view(),name="dashboard"),
    #  URL de clientes
    path('clientes/',views.ClienteView.as_view(),name="clientes"),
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
    path('pecas/',views.PecasView.as_view(),name="pecas"),
    path('pecas/cadastrar',views.PecaCreateView.as_view(), name="cadastrar_peca"),
    path('pecas/<int:pk>/editar',views.PecaUpdateView.as_view(), name="editar_peca"),

    # URL de orçamentos
    path('orcamentos/',views.OrcamentoView.as_view(),name="orcamentos"),
    path('orcamentos/cadastrar',views.OrcamentoCreateView.as_view(),name="cadastrar_orcamento"),
    path('orcamentos/<int:pk>/editar', views.OrcamentoUpdateView.as_view(),name="editar_orcamento"),
    
    # URL de Deletar Registros
    # path("excluir/<str:tabela>/<int:pk>/", views.ExcluirRegistroView.as_view(), name="excluir"),
    path("clientes/<int:pk>/excluir/", views.ClienteExcluirView.as_view(), name="cliente_excluir"),
    path("veiculos/<int:pk>/excluir/", views.VeiculoExcluirView.as_view(), name="veiculo_excluir"),
    path("pecas/<int:pk>/excluir/", views.PecaExcluirView.as_view(), name="peca_excluir"),
    path('mecanicos/<int:pk>/excluir', views.MecanicoExcluirView.as_view(),name="mecanico_excluir"),
    path("orcamentos/<int:pk>/excluir/", views.OrcamentoExcluirView.as_view(), name="orcamento_excluir"),
]