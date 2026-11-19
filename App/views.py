from django.shortcuts import render, redirect
from django.contrib import messages
from django.http import JsonResponse
from django.db.models import F
from django.views.decorators.http import require_GET
from django.forms.models import model_to_dict
from django.views import View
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
        {'text':'Visão Geral','url':'dashboard','icone':'layout-dashboard.svg',},
        {'text':'Clientes','url':'clientes','icone':'users.svg',},
        {'text':'Mecanicos','url':'mecanicos','icone':'user-round-cog.svg'},
        {'text':'Veiculos','url':'veiculos','icone':'car-front.svg',},
        {'text':'Peças','url':'pecas','icone':'package.svg',},
        {'text':'Orçamentos','url':'orcamentos','icone':'file-text.svg',},
    ]


def ExcluirRegistro(request, tabela, pk):
    registro = tables.get(tabela)
    
    tabelas = {'Veiculo': models.Veiculo}
    modelo = tabelas['Veiculo']
    registro = modelo.objects.get(id=pk)
    # model = registro['model'].objects.get(id=pk)
    if registro is None:
        return redirect('error')

    if request.method == 'POST':
        modelo.delete()
        return redirect(registro['url'])
    
    context = {
        'titulo':'teste','tabela':'teste',
        'descricao':'Confira os dados do registro antes de confirmar a exclusão.',
        "registro": modelo
    }
    
    return render(request, "excluir.html", context)

def Erro(request):
    context = {
        'titulo': 'Pagina de Error 404'
    }
    return render(request, "error.html",context)

class IndexView(View):
    
    def get(self, request):
        context = {
            'titulo': 'Bem-Vindo',
        }
        return render(request, "index.html", context)


class Dash(View):
    def get(self, request, *args, **kwargs):
        context = {
            'titulo': 'Dashboard',
            'nav': nav
        }
        return render(request,"pages/dashboard.html", context)
    
# CRUD DE CLIENTES
class ClienteView(View):

    def get(self, request, *args, **kwargs):
        clientes = models.Cliente.objects.all()
        context = {
            'titulo':'Clientes',
            'dados': {
                'clientes':clientes,
            },
            'nav': nav
        }
        return render(request, "cliente/lista.html", context)

class ClienteCreateView(View):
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

class ClienteUpdateView(View):
    form_class = forms.ClienteModelForm
    template_name = "cliente/form.html"

    def render_form(self, request, form):
        context = {'titulo': 'Clientes','acao': 'Editar','nav': nav,'form': form}
        return render(request, self.template_name, context)

    def get(self, request,pk, *args, **kwargs):
        cliente = models.Cliente.objects.get(id=pk)
        form = self.form_class(instance=cliente)
        return self.render_form(request, form)

    def post(self, request, pk, *args, **kwargs):
        cliente = models.models.Cliente.objects.get(id=pk)
        form = self.form_class(request.POST, instance=cliente)

        if form.is_valid():
            form.save()
            messages.success(request, 'Cliente atualizado com sucesso!')
            return redirect("clientes")

        messages.error(request, 'Erro ao editar cliente')
        return self.render_form(request, form)


# CRUD DE MECANICOS
class MecanicosView(View):
    
    def get(request, *args, **kwargs):
        mecanicos = models.Mecanico.objects.all()
        
        context = {
            'titulo': 'Mecanicos',
            'dados': {
                'mecanicos': mecanicos,
            },
            'tabela': models.Mecanico,
            'nav': nav
        }
        return render(request, "mecanico/lista.html", context)

class MecanicosCreateView(View):
    form_class = forms.MecanicoModelForm
    template_name = "mecanico/form.html"
    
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
            
            messages.success(request, 'Veiculo cadastrado com sucesso!')
            redirect("Mecanicos")
            
        messages.error(request,"Erro ao cadastrar Mecanico")
        return self.render_form(request, form)
    
class MecanicoUpdateView(View):
    form_class = forms.MecanicoModelForm
    template_name = "mecanico/form.html"
    
    def render_form(self, request, form):
        context = {'titulo': 'Mecanicos','acao': 'Editar','form': form,'nav': nav}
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

# CRUD DE VEICULOS
class VeiculoView(View):
    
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
        return render(request, "veiculo/lista.html", context)

class VeiculoCreateView(View):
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

class VeiculoUpdateView(View):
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
        veiculo = models.Veiculo.objects.get(id=pk)
        form = self.form_class(request.POST, instance=veiculo)

        if form.is_valid():
            form.save()
            messages.success(request, 'Veiculo atualizado com sucesso!')

            return redirect("veiculos")

        messages.error(request, f"Erro ao atualizar veiculo: {veiculo.marca}/{veiculo.modelo}")
        return self.render_form(request, form)

class VeiculoDeleteView(View):
    form_class = forms.VeiculoModelForm
    template_name = "excluir.html"

    def render_form(self, request, form):
        context = {'titulo': 'Veiculos','acao': 'Excluir','nav': nav,'form': form}
        return render(request, self.template_name, context)

    def post(self, request, pk, *args, **kwargs):
        veiculo = models.Veiculo.objects.get(id=pk)
        form = self.form_class(request.POST, instance=veiculo)
        form.delete() # Exclui o veiculo do banco de dados
        messages.success(request, 'Veiculo excluído com sucesso!') # Adiciona uma mensagem de sucesso para o usuário
        return redirect("veiculos")

        # messages.error(request, 'Erro ao excluir veiculo')
        # return self.render_form(request, form)

# def exVeiculo(request, pk):
#     veiculo = Veiculo.objects.get(id=pk)
#     #print(contato)
#     if request.method == 'POST':
#         form = VeiculoModelForm(request.POST)
#         if form.is_valid():
#             veiculo.delete()
#             return redirect("veiculos")
#     context = {
#             "titulo":"veiculo",
#             'descricao':'Confira os dados do veículo antes de confirmar a exclusão.',
#             "registro": veiculo
#     }
#     return render(request, "excluir.html", context)

# CRUD DE PEÇAS

class PecasView(View):
    template_name = "peca/lista.html"
    
    def get(self, request, *args, **kwargs):
        pecas = models.Peca.objects.all()
        context = {'titulo': 'Peças','dados': {'pecas':pecas,},'nav': nav}
        return render(request, self.template_name, context)
    
class PecaCreateView(View):
    form_class = forms.PecaModelForm
    template_name = "peca/form.html"
    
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

class PecaUpdateView(View):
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

class OrcamentoView(View):
    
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
        return render(request, "orcamento/lista.html", context)

class OrcamentoCreateView(View):
    form_class = forms.OrcamentoModelForm
    template_name = "orcamento/form.html"
    
    def render_form(self, request, form):
        context = {'titulo': 'Orçamentos','acao':'Cadastrar','form': form, 'nav': nav}
        return render(request, self.template_name, context)
    
    def get(self, request):
        form = self.form_class()
        return self.render_form(request, form)
    
    def post(self, request):
        form = self.form_class(request.POST)
        
        if form.is_valid():
            form.save()
            messages.success("Orçamento cadastrado com sucesso")
            return redirect("orcamentos")

        messages.error("Erro ao cadastrar a orçamento")
        return self.render_form(request, form)

class OrcamentoUpdateView(View):
    form_class = forms.OrcamentoModelForm
    template_name = "orcamento/form.html"
    
    def render_form(self, request, form):
            context = {'titulo': 'Orçamentos','acao':'Editar','form': form, 'nav': nav}
            return render(request, self.template_name, context)
        
    def get(self, request, pk):
        orcamento = models.Orcamento.objects.get(id=pk)
        form = self.form_class(instance=orcamento)
        return self.render_form(request, form)
    
    def post(self, request, pk):
        orcamento = models.Orcamento.objects.get(id=pk)
        form = self.form_class(request.POST, instance=orcamento)
        
        if form.is_valid():
            form.save()
            messages.success(request, "Orçamento editado com sucesso")
            return redirect("pecas")
        
        messages.error(request, f"Erro ao editar orçamento")
        return self.render_form(request, form)