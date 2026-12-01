from django.shortcuts import render, redirect
from django.contrib import messages
from django.http import JsonResponse
from django.db.models import F
from django.views.decorators.http import require_GET
from django.forms.models import model_to_dict
from django.views import View
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.contrib.auth.views import LoginView
from django.views.generic import ListView
# from django.contrib.auth.decorators import login_required
from . import models
from . import forms
tables = {
    'mecanico' : {
        'titulo':'Mecanicos',
        'nome': 'mecanico',
        'url':'mecanicos',
        'model': models.Mecanico,
        'form': forms.MecanicoModelForm
    },
    'peca' : {
        'titulo':'Peças',
        'nome': 'peca',
        'url': 'pecas',
        'model': models.Peca,
        'form':forms.PecaModelForm
    }
}

nav = [
        # {'text':'Visão Geral','url':'dashboard','icone':'layout-dashboard.svg',},
        {'text':'Clientes','url':'clientes','icone':'users.svg',},
        {'text':'Mecanicos','url':'mecanicos','icone':'user-round-cog.svg'},
        {'text':'Veiculos','url':'veiculos','icone':'car-front.svg',},
        {'text':'Peças','url':'pecas','icone':'package.svg',},
        {'text':'Orçamentos','url':'orcamentos','icone':'file-text.svg',},
    ]

# Cadastre aqui cada tabela que pode ser excluída
tabelas = {
    'veiculo':   {'model': models.Veiculo,   'nome': 'Veículo',   'url': 'veiculos'},
    'cliente':   {'model': models.Cliente,   'nome': 'Cliente',   'url': 'clientes'},
    'peca':      {'model': models.Peca,      'nome': 'Peça',      'url': 'pecas'},
    'orcamento': {'model': models.Orcamento, 'nome': 'Orçamento', 'url': 'orcamentos'},
}

@require_GET # Garante que a view só aceite o método HTTP GET
def filtros_Mecanico(request):
    dados = models.Mecanico.objects.all().filter()
    nome = request.GET.get('nome','').strip() # strip() evita espaços vazios
    if nome:
        dados = dados.filter(nome__icontains=nome)
        
    dados = dados.values(
        'id','nome','cpf','telefone')
    
    return JsonResponse({'status': 'sucesso', 'resultado': list(dados)})

@require_GET # Garante que a view só aceite o método HTTP GET
def filtros_Orcamento(request):
    dados = models.Orcamento.objects.all()
    nome = request.GET.get('nome','').strip() # strip() evita espaços vazios
    
    if nome:
        dados = dados.filter(veiculo__proprietario__nome__icontains=nome)
        
    dados = dados.values(
        'id', 'data_criacao',
        cliente=F('veiculo__proprietario__nome'),
        modelo=F('veiculo__modelo'),
        placa=F('veiculo__placa'),
        status_descricao=F('status__descricao'))
    
    return JsonResponse({'status': 'sucesso', 'resultado': list(dados)})



@require_GET # Garante que a view só aceite o método HTTP GET
def filtros_Peca(request):
    dados = models.Peca.objects.all().filter()
    nome = request.GET.get('nome','').strip() # strip() evita espaços vazios
    if nome:
        dados = dados.filter(nome__contains=nome)
        
    dados = dados.values(
        'id', 'nome', 'custo', 'valor_venda', 'estoque',
        'estoque_minimo', 'unidade_medida')
    
    return JsonResponse({'status': 'sucesso', 'resultado': list(dados)})

@require_GET # Garante que a view só aceite o método HTTP GET
def filtros_cliente(request):
    dados = models.Cliente.objects.all().filter()
    nome = request.GET.get('nome','').strip() # strip() evita espaços vazios
    # ativo = request.GET
    if nome:
        dados = dados.filter(nome__contains=nome)
        
    dados = dados.values(
        'id','nome','email','cpf','tipo','telefone','status')
    
    return JsonResponse({'status': 'sucesso', 'resultado': list(dados)})

@require_GET # Garante que a view só aceite o método HTTP GET
def filtros_veiculo(request):
    dados = models.Veiculo.objects.all()
    marca = request.GET.get('marca','').strip() # strip() evita espaços vazios
    placa = request.GET.get('placa','').strip()
    if marca:
        dados = dados.filter(marca__nome__istartswith=marca)
        
    if placa:
        dados = dados.filter(placa__istartswith=placa)
    
    # Usar .values(): retorna um dicionario puro em python
    # O nome de cada valor do dicionario é igual ao nome das coluna do banco
    # F() : permite renomear o nome de uma coluna vinda do banco. Funciona como o AS em SQL
    # list() converte o querySet vindo do models
        # O json não le dados direto de QuerySet
    dados = dados.values(
        'id','placa','modelo','quilometragem','status',
        cliente=F('proprietario__nome'),
        nome_marca=F('marca__nome'))
    
    return JsonResponse({'status': 'sucesso', 'resultado': list(dados)})

# def ExcluirRegistroCliente(request, pk):
#     registro = tables.get(models.Cliente)
    
#     tabelas = {'Veiculo': models.Veiculo}
#     modelo = tabelas['Veiculo']
#     registro = modelo.objects.get(id=pk)
#     # model = registro['model'].objects.get(id=pk)
#     if registro is None:
#         return redirect('error')

#     if request.method == 'POST':
#         modelo.delete()
#         return redirect(registro['url'])
    
#     context = {
#         'titulo':'teste','tabela':'teste',
#         'descricao':'Confira os dados do registro antes de confirmar a exclusão.',
#         "registro": modelo
#     }
    
#     return render(request, "excluir.html", context)

def Erro(request):
    context = {
        'titulo': 'Pagina de Error 404'
    }
    return render(request, "error.html",context)

class IndexView(View):
    def get(self, request):
        return redirect('login')

class Dash(LoginRequiredMixin, PermissionRequiredMixin, View):
    permission_required = "superuser"
    def get(self, request, *args, **kwargs):
        context = {
            'titulo': 'Dashboard',
            'nav': nav
        }
        return render(request,"pages/dashboard.html", context)
    
# CRUD DE CLIENTES
class ClienteView(LoginRequiredMixin, ListView):
    template_name = "pages/clientes.html"
    
    def renderPage(self, request, dados):
        context = {
            'titulo':'Clientes',
            'dados': {
                'clientes': dados,
            },
            'nav': nav
        }
        return render(request, self.template_name, context)
        
    def get(self, request, *args, **kwargs):
        clientes = models.Cliente.objects.all()
        
        return self.renderPage(request, clientes)
        # return render(request, "cliente/lista.html", context)

class ClienteCreateView(LoginRequiredMixin, View):
    form_class = forms.ClienteModelForm
    template_name = "cliente/form.html"

    def render_form(self, request, form):
        context = {'titulo': 'Clientes','acao': 'Cadastrar','form': form,'nav': nav}
        return render(request, self.template_name, context)

    def get(self, request, *args, **kwargs):
        form = self.form_class()
        return self.render_form(request, form)

    def post(self, request, *args, **kwargs):
        form = self.form_class(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, 'Cliente cadastrado com sucesso!')
            return redirect("clientes")

        messages.error(request, 'Erro ao cadastrar cliente')
        return self.render_form(request, form)

class ClienteUpdateView(LoginRequiredMixin, View):
    form_class = forms.ClienteModelForm
    template_name = "cliente/form.html"

    def render_form(self, request, form):
        context = {'titulo': 'Clientes','acao': 'Atualizar','nav': nav,'form': form}
        return render(request, self.template_name, context)

    def get(self, request,pk, *args, **kwargs):
        cliente = models.Cliente.objects.get(id=pk)
        form = self.form_class(instance=cliente)
        return self.render_form(request, form)

    def post(self, request, pk, *args, **kwargs):
        cliente = models.Cliente.objects.get(id=pk)
        form = self.form_class(request.POST, instance=cliente)

        if form.is_valid():
            form.save()
            messages.success(request, 'Cliente atualizado com sucesso!')
            return redirect("clientes")

        messages.error(request, 'Erro ao editar cliente')
        return self.render_form(request, form)


# CRUD DE MECANICOS
class MecanicosView(LoginRequiredMixin, ListView):
    
    def get(self,request, *args, **kwargs):
        mecanicos = models.Mecanico.objects.all()
        
        context = {
            'titulo': 'Mecanicos',
            'dados': {
                'mecanicos': mecanicos,
            },
            'tabela': models.Mecanico,
            'nav': nav
        }
        return render(request, "pages/mecanicos.html", context)

class MecanicosCreateView(LoginRequiredMixin,PermissionRequiredMixin, View):
    form_class = forms.MecanicoModelForm
    template_name = "mecanico/form.html"
    permission_required = "app.add_mecanico"
    
    def render_form(self,request, form):
        context = {'titulo': 'Mecanicos','acao': 'Cadastrar','form': form,'nav': nav}
        return render(request, self.template_name, context)
    
    def get(self, request, *args, **kwargs):
        form = self.form_class()
        return self.render_form(request, form)
    
    def post(self, request, *args, **kwargs):
        form = self.form_class(request.POST)
        
        if form.is_valid():
            form.save()
            
            messages.success(request, 'mecanico cadastrado com sucesso!')
            return redirect("mecanicos")
            
        messages.error(request,"Erro ao cadastrar Mecanico")
        return self.render_form(request, form)
    
class MecanicoUpdateView(LoginRequiredMixin, View):
    form_class = forms.MecanicoModelForm
    template_name = "mecanico/form.html"
    
    def render_form(self, request, form):
        context = {'titulo': 'Mecanicos','acao': 'Atualizar','form': form,'nav': nav}
        return render(request, self.template_name, context)
    
    def get(self, request, pk, *args, **kwargs):
        mecanico = models.Mecanico.objects.get(id=pk)
        form = self.form_class(instance=mecanico)
        return self.render_form(request, form)
    
    def post(self, request, pk, *args, **kwargs):
        mecanico = models.Mecanico.objects.get(id=pk)
        form = self.form_class(request.POST,instance=mecanico)
        
        if form.is_valid():
            form.save()
            
            messages.success(request, "Mecanico editado com sucesso")
            return redirect('mecanicos')
            
        messages.error(request,f"Erro ao editar mecanico: {mecanico.nome}")
        return self.render_form(request, form)
    

# CRUD DE VEICULOS
class VeiculoView(LoginRequiredMixin, View):
    
    def get(self, request, *args, **kwargs):
        # all() : retorna uma instancia do banco de dados
        veiculos = models.Veiculo.objects.all()
        marcas = models.Marca.objects.all()
        context = {
            'titulo':'Veiculos',
            'dados': {
                'veiculos':veiculos,
                'marcas': marcas,
            },
            'nav': nav,
        }
        return render(request, "pages/veiculos.html", context)

class VeiculoCreateView(LoginRequiredMixin, View):
    form_class = forms.VeiculoModelForm
    template_name = "veiculo/form.html"

    def render_form(self, request, form):
        context = {'titulo': 'Veiculos','acao': 'Cadastrar','form': form,'nav': nav}
        return render(request, self.template_name, context)
    
    def get(self, request, *args, **kwargs):
        form = self.form_class()
        return self.render_form(request, form)
    
    def post(self, request, *args, **kwargs):
        form = self.form_class(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, 'Veiculo cadastrado com sucesso!')
            return redirect("veiculos") 

        messages.error(request, 'Erro ao cadastrar veiculo')
        return self.render_form(request, form)   

class VeiculoUpdateView(LoginRequiredMixin, View):
    form_class = forms.VeiculoModelForm
    template_name = "veiculo/form.html"

    def render_form(self, request, form):
        context = {'titulo': 'Veiculos','acao': 'Atualizar','nav': nav,'form': form}
        return render(request, self.template_name, context)

    def get(self, request, pk, *args, **kwargs):
        veiculo = models.Veiculo.objects.get(id=pk)
        form = self.form_class(instance=veiculo)

        return self.render_form(request, form)

    def post(self, request, pk, *args, **kwargs):
        id = int(pk)
        veiculo = models.Veiculo.objects.get(id=id)
        form = self.form_class(request.POST, instance=veiculo)

        if form.is_valid():
            form.save()
            messages.success(request, 'Veiculo atualizado com sucesso!')

            return redirect("veiculos")

        messages.error(request, f"Erro ao atualizar veiculo: {veiculo.marca}/{veiculo.modelo}")
        return self.render_form(request, form)

# CRUD DE PEÇAS

class PecasView(LoginRequiredMixin, View):
    template_name = "pages/pecas.html"
    
    def get(self, request, *args, **kwargs):
        pecas = models.Peca.objects.all()
        context = {'titulo': 'Peças','dados': {'pecas':pecas,},'nav': nav}
        return render(request, self.template_name, context)
    
class PecaCreateView(LoginRequiredMixin,PermissionRequiredMixin, View):
    form_class = forms.PecaModelForm
    template_name = "peca/form.html"
    permission_required = "app.add_peca"
    
    def render_form(self, request, form):
        context = {'titulo': 'Peças','acao':'Cadastrar','form': form, 'nav': nav}
        return render(request, self.template_name, context)
    
    def get(self, request):
        form = self.form_class()
        return self.render_form(request, form)
    
    def post(self, request):
        form = self.form_class(request.POST)
        
        if form.is_valid():
            form.save()
            messages.success("Peça cadastrado com sucesso")
            return redirect("pecas")

        messages.error("Erro ao cadastrar a peça")
        return self.render_form(request, form)

class PecaUpdateView(LoginRequiredMixin, View):
    form_class = forms.PecaModelForm
    template_name = "peca/form.html"
    
    def render_form(self, request, form):
            context = {'titulo': 'Peças','acao':'Cadastrar','form': form, 'nav': nav}
            return render(request, self.template_name, context)
        
    def get(self, request, pk):
        peca = models.Peca.objects.get(id=pk)
        form = self.form_class(instance=peca)
        return self.render_form(request, form)
    
    def post(self, request, pk):
        peca = models.Peca.objects.get(id=pk)
        form = self.form_class(request.POST, instance=peca)
        
        if form.is_valid():
            form.save()
            messages.success(request, "Peça editado com sucesso")
            return redirect("pecas")
        
        messages.error(request, f"Erro ao editar peça: {peca.nome}")
        return self.render_form(request, form)
    

# CRUD DE ORÇAMENTOS
class OrcamentoView(LoginRequiredMixin, View):
    
    def get(self, request, *args, **kwargs):
        # all() : retorna uma instancia do banco de dados
        orcamentos = models.Orcamento.objects.all()
        context = {
            'titulo':'Orçamentos',
            'dados': {
                'orcamentos':orcamentos,
            },
            'nav': nav,
        }
        return render(request, "pages/orcamentos.html", context)

class OrcamentoCreateView(LoginRequiredMixin,PermissionRequiredMixin, View):
    form_class = forms.OrcamentoModelForm
    template_name = "orcamento/form.html"
    permission_required = "app.add_orcamento"
    
    def render_form(self, request, form, formset):
        context = {
            'titulo': 'Orçamentos',
            'acao':'Cadastrar',
            'form': form,
            'formset': formset, 
            'nav': nav
            }
        return render(request, self.template_name, context)
    
    def get(self, request):
        form = self.form_class()
        formset = forms.OrcamentoPecaFormSet()
        return self.render_form(request, form, formset)
    
    def post(self, request):
        form = self.form_class(request.POST)
        formset = forms.OrcamentoPecaFormSet(request.POST)
        
        if form.is_valid() and formset.is_valid():
            orcamento = form.save()
            formset.instance = orcamento
            formset.save()
            
            messages.success(request,"Orçamento cadastrado com sucesso")
            return redirect("orcamentos")

        messages.error("Erro ao cadastrar a orçamento")
        return self.render_form(request, form, formset)

class OrcamentoUpdateView(LoginRequiredMixin, View):
    form_class = forms.OrcamentoModelForm
    template_name = "orcamento/form.html"
    
    def render_form(self, request, form, formset):
            context = {
                'titulo': 'Orçamentos',
                'acao':'Atualizar',
                'form': form,
                'formset': formset, 
                'nav': nav
                }
            return render(request, self.template_name, context)
        
    def get(self, request, pk):
        orcamento = models.Orcamento.objects.get(id=pk)
        form = self.form_class(instance=orcamento)
        formset = forms.OrcamentoPecaFormSet(instance=orcamento)
        return self.render_form(request, form, formset)
    
    def post(self, request, pk):
        orcamento = models.Orcamento.objects.get(id=pk)
        form = self.form_class(request.POST, instance=orcamento)
        formset = forms.OrcamentoPecaFormSet(request.POST,instance=orcamento)
        
        if form.is_valid() and formset.is_valid():
            orcamento = form.save()
            formset.instance = orcamento
            formset.save()
            
            messages.success(request,"Orçamento atualizado com sucesso")
            return redirect("orcamentos")
        
        messages.error(request, f"Erro ao editar orçamento")
        return self.render_form(request, form, formset)


class MecanicoExcluirView(View):
    nome = "Mecânico"
    redirect_url = "mecanicos"
    template_name = "pages/excluir.html"

    def get(self, request, pk, *args, **kwargs):
        registro = models.Mecanico.objects.get(id=pk)

        context = {
            'titulo': self.nome,
            'tabela': self.nome,
            'descricao': 'Confira os dados do registro antes de confirmar a exclusão.',
            'registro': registro,
            'cancelar_url': self.redirect_url,
            'nav': nav,
        }
        return render(request, self.template_name, context)

    def post(self, request, pk, *args, **kwargs):
        registro = models.Mecanico.objects.get(id=pk)

        registro.delete()
        messages.success(request, f"{self.nome} excluído(a) com sucesso!")

        return redirect(self.redirect_url)


class ClienteExcluirView(View):
    nome = "Cliente"
    redirect_url = "clientes"
    template_name = "pages/excluir.html"
    
    def get(self, request, pk, *args, **kwargs):
        registro = models.Cliente.objects.get(id=pk)

        context = {
            'titulo': self.nome,
            'tabela': self.nome,
            'descricao': 'Confira os dados do registro antes de confirmar a exclusão.',
            'registro': registro,
            'cancelar_url': self.redirect_url,
            'nav': nav,
        }
        return render(request, self.template_name, context)
    
    def post(self, request, pk, *args, **kwargs):
        registro = models.Cliente.objects.get(id=pk)

        registro.delete()
        messages.success(request, f"{self.nome} excluído(a) com sucesso!")

        return redirect(self.redirect_url)

class VeiculoExcluirView(View):
    nome = "Veiculo"
    redirect_url = "veiculos"
    template_name = "pages/excluir.html"

    def get(self, request, pk, *args, **kwargs):
        registro = models.Orcamento.objects.get(id=pk)

        context = {
            'titulo': self.nome,
            'tabela': self.nome,
            'descricao': 'Confira os dados do registro antes de confirmar a exclusão.',
            'registro': registro,
            'cancelar_url': self.redirect_url,
            'nav': nav,
        }
        return render(request, self.template_name, context)
        
    def post(self, request, pk, *args, **kwargs):
        registro = models.Orcamento.objects.get(id=pk)

        registro.delete()
        messages.success(request, f"{self.nome} excluído(a) com sucesso!")

        return redirect(self.redirect_url)

class OrcamentoExcluirView(View):
    nome = "Orçamento"
    redirect_url = "orcamentos"
    template_name = "pages/excluir.html"

    def get(self, request, pk, *args, **kwargs):
        registro = models.Orcamento.objects.get(id=pk)

        context = {
            'titulo': self.nome,
            'tabela': self.nome,
            'descricao': 'Confira os dados do registro antes de confirmar a exclusão.',
            'registro': registro,
            'cancelar_url': self.redirect_url,
            'nav': nav,
        }
        return render(request, self.template_name, context)
    
    def post(self, request, pk, *args, **kwargs):
        registro = models.Orcamento.objects.get(id=pk)

        registro.delete()
        messages.success(request, f"{self.nome} excluído(a) com sucesso!")

        return redirect(self.redirect_url)


class PecaExcluirView(View):
    nome = "Peça"
    redirect_url = "pecas"
    template_name = "pages/excluir.html"

    def get(self, request, pk, *args, **kwargs):
            registro = models.Peca.objects.get(id=pk)
    
            context = {
                'titulo': self.nome,
                'tabela': self.nome,
                'descricao': 'Confira os dados do registro antes de confirmar a exclusão.',
                'registro': registro,
                'cancelar_url': self.redirect_url,
                'nav': nav,
            }
            return render(request, self.template_name, context)
        
    def post(self, request, pk, *args, **kwargs):
        registro = models.Peca.objects.get(id=pk)

        registro.delete()
        messages.success(request, f"{self.nome} excluído(a) com sucesso!")

        return redirect(self.redirect_url)