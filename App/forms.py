from django import forms
from .models import Cliente, Mecanico, Marca, Veiculo, Peca, Orcamento, StatusOrcamento, OrcamentoPeca
from django.forms import ModelForm, inlineformset_factory
from django.forms import formset_factory

class ClienteModelForm(forms.ModelForm):
    class Meta:
        model = Cliente
        fields = ['nome','email','cpf','telefone']
        labels = {
            'nome': 'Nome Completo*',
            'email': 'E-mail*',
            'cpf': 'CPF*',
            'telefone': 'Celular / WhatsApp*'
        }
        # Usar o widgets me permite estilizar de forma mais personalizada cada input e label do formulario de acordo com cada fields
        widgets = {
            'nome': forms.TextInput(attrs={
                'class':'w-full bg-white border-2 border-[#E3E8F0] rounded-lg py-3 px-2.5','placeholder': 'Digite o nome do cliente'}),
            'email': forms.TextInput(attrs={
                'class':'w-full bg-white border-2 border-[#E3E8F0] rounded-lg py-3 px-2.5','placeholder':'@gmail.com'}),
            'cpf': forms.TextInput(attrs={
                'class':'w-full bg-white border-2 border-[#E3E8F0] rounded-lg py-3 px-2.5','placeholder':'Digite o CPF do cliente'}),
            'telefone': forms.TextInput(attrs={
                'class':'w-full bg-white border-2 border-[#E3E8F0] rounded-lg py-3 px-2.5', 'placeholder':'(18) 00000-0000'}),
        }


class MecanicoModelForm(forms.ModelForm):
    class Meta:
        model = Mecanico
        fields = ['nome','cpf','telefone']
        labels = {
            'nome':'Nome',
            'cpf':'CPF',
            'telefone':'Telefone'
        }
        
        widgets = {
            'nome': forms.TextInput(attrs={
                'class':'w-full bg-white border-2 border-[#E3E8F0] rounded-lg py-3 px-2.5','placeholder': 'Digite o nome do mecanico'}),
            'cpf': forms.TextInput(attrs={
                'class':'w-full bg-white border-2 border-[#E3E8F0] rounded-lg py-3 px-2.5','placeholder':'Digite o CPF do mecanico'}),
            'telefone': forms.TextInput(attrs={
                'class':'w-full bg-white border-2 border-[#E3E8F0] rounded-lg py-3 px-2.5', 'placeholder':'(18) 00000-0000'}),
        }
        

class MarcaModelForm(forms.ModelForm):
    class Meta:
        model = Marca
        fields = ['nome']

class VeiculoModelForm(forms.ModelForm):
    class Meta:
        model = Veiculo
        fields = ['placa','marca','modelo', 'proprietario', 'tipo_veiculo', 'ano_fabricacao', 'ano_modelo', 'cor']
        labels = {
                    'placa': 'Placa*',
                    'marca': 'Marca*',
                    'modelo': 'Modelo*',
                    'proprietario': 'Proprietario*',
                    'tipo_veiculo': 'Tipo Veiculo*',
                    'ano_fabricacao':'Ano de Fabricação*',
                    'ano_modelo': 'Ano de Modelo*',
                    'cor': 'Cor*'
                }
        widgets = {
                    'placa': forms.TextInput(attrs={
                        'class':'w-full bg-white border-2 border-[#E3E8F0] rounded-lg py-3 px-2.5',
                        'placeholder': 'Placa do veiculo'}),
                    'marca': forms.Select(attrs={
                        'class':'w-full bg-white border-2 border-[#E3E8F0] rounded-lg py-3 px-2.5 appearance-none cursor-pointer'}),
                    'modelo': forms.TextInput(attrs={
                        'class':'w-full bg-white border-2 border-[#E3E8F0] rounded-lg py-3 px-2.5',
                        'placeholder': 'Modelo do veiculo'}),
                    'proprietario': forms.Select(attrs={
                        'class':'w-full bg-white border-2 border-[#E3E8F0] rounded-lg py-3 px-2.5 appearance-none cursor-pointer',
                        'placeholder':'Proprietário do veiculo'}),
                    'tipo_veiculo': forms.Select(attrs={
                        'class':'w-full bg-white border-2 border-[#E3E8F0] rounded-lg py-3 px-2.5 appearance-none cursor-pointer',
                        'placeholder':'Tipo do veiculo'}),
                    'ano_fabricacao': forms.NumberInput(attrs={
                        'class':'w-full bg-white border-2 border-[#E3E8F0] rounded-lg py-3 px-2.5',
                        'placeholder': 'Ano de fabricação'}),
                    'ano_modelo': forms.NumberInput(attrs={
                        'class':'w-full bg-white border-2 border-[#E3E8F0] rounded-lg py-3 px-2.5',
                        'placeholder': 'Ano de modelo'}),
                    'cor': forms.TextInput(attrs={
                        'class':'w-full bg-white border-2 border-[#E3E8F0] rounded-lg py-3 px-2.5',
                        'placeholder': 'Cor do veiculo'}),
                }

class PecaModelForm(forms.ModelForm):
    class Meta:
        model = Peca
        fields = ['nome','custo', 'valor_venda', 'estoque','estoque_minimo','estoque_maximo','unidade_medida']
        labels = {
            'nome':'Nome peça',
            'custo':'Custo',
            'valor_venda':'Valor venda',
            'estoque':'Estoque',
            'estoque_minimo':'Estoque Minimo',
            'estoque_maximo':'Estoque Maximo',
            'unidade_media':'Unidade de medida'
        }
        widgets = {
            'nome': forms.TextInput(attrs={
                'class':'w-full bg-white border-2 border-[#E3E8F0] rounded-lg py-3 px-2.5',
                'placeholder': 'Digite nome da peça'}),
            'custo':forms.NumberInput(attrs={
                'class':'w-full bg-white border-2 border-[#E3E8F0] rounded-lg py-3 px-2.5',
                'placeholder': 'Custo: R$ 0,00'}),
            'valor_venda': forms.NumberInput(attrs={
                'class':'w-full bg-white border-2 border-[#E3E8F0] rounded-lg py-3 px-2.5',
                'placeholder': 'Valor de venda'}),
            'estoque': forms.NumberInput(attrs={
                'class':'w-full bg-white border-2 border-[#E3E8F0] rounded-lg py-3 px-2.5',
                'placeholder': 'Estoque ex.: 1'}),
            'estoque_minimo': forms.NumberInput(attrs={
                'class':'w-full bg-white border-2 border-[#E3E8F0] rounded-lg py-3 px-2.5',
                'placeholder': 'estoque minimo ex.: 1'}),
            'estoque_maximo': forms.NumberInput(attrs={
                'class':'w-full bg-white border-2 border-[#E3E8F0] rounded-lg py-3 px-2.5',
                'placeholder': 'estoque maximo ex:. 20'}),
            'unidade_medida': forms.Select(attrs={
                'class':'w-full bg-white border-2 border-[#E3E8F0] rounded-lg py-3 px-2.5 appearance-none cursor-pointer'}),
        }
        


class StatusOrcamentoModelForm(forms.ModelForm):
    class Meta:
        model = StatusOrcamento
        fields = ['descricao']

class OrcamentoModelForm(forms.ModelForm):

    class Meta:
        model = Orcamento
        fields = ['veiculo', 'status',]
        labels = {
            'veiculo':'Veiculo',
            'status':'Status',
        }
        widgets = {
            'veiculo': forms.Select(attrs={
                'class':'w-full bg-white border-2 border-[#E3E8F0] rounded-lg py-3 px-2.5 appearance-none cursor-pointer'}),
            'status': forms.Select(attrs={
                'class':'w-full bg-white border-2 border-[#E3E8F0] rounded-lg py-3 px-2.5 appearance-none cursor-pointer'}),
        }

class OrcamentoPecaModelForm(forms.ModelForm):
    
    class Meta:
        model = OrcamentoPeca
        fields = ['peca','quantidade','valor_cobrado']
        
        widgets={
                'peca': forms.Select(attrs={
                'class':'w-full bg-white border-2 border-[#E3E8F0] rounded-lg py-3 px-2.5 appearance-none cursor-pointer'}),
                'quantidade': forms.NumberInput(attrs={
                'class':'w-full bg-white border-2 border-[#E3E8F0] rounded-lg py-3 px-2.5',
                'placeholder': 'estoque maximo ex:. 20'}),
                'valor_cobrado': forms.NumberInput(attrs={
                'class':'w-full bg-white border-2 border-[#E3E8F0] rounded-lg py-3 px-2.5',
                'placeholder': 'estoque maximo ex:. 20'}),
            }
    
    
OrcamentoPecaFormSet = inlineformset_factory(
    parent_model= Orcamento,
    model=OrcamentoPeca,
    form=OrcamentoPecaModelForm,
    fields=('peca', 'quantidade','valor_cobrado'),
    extra=1,
    can_delete=True, 
)