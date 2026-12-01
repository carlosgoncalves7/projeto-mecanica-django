"""
Popula o banco da oficina com dados de exemplo coerentes.

Onde colocar:
    seu_app/management/__init__.py            (vazio)
    seu_app/management/commands/__init__.py   (vazio)
    seu_app/management/commands/popular_banco.py   (este arquivo)

Uso:
    python manage.py popular_banco
    python manage.py popular_banco --limpar     # apaga os dados e recria
    python manage.py popular_banco --seed 42    # resultado reproduzível
"""
import random
import re
import string
import unicodedata
from datetime import timedelta
from decimal import Decimal, ROUND_HALF_UP

from django.core.management.base import BaseCommand
from django.db import transaction
from django.utils import timezone

from ...models import (
    Cliente, Marca, Mecanico, Orcamento, OrcamentoPeca,
    Peca, StatusOrcamento, Veiculo,
)

# ----------------------------------------------------------------------------
# Quantidades (ajuste à vontade)
# ----------------------------------------------------------------------------
QTD_CLIENTES = 40
QTD_CLIENTES_PJ = 8      # dos clientes acima, quantos são pessoa jurídica
QTD_MECANICOS = 15
QTD_VEICULOS = 50
QTD_ORCAMENTOS = 70

UN = Peca.UnidadeMedida.UNIDADE
LT = Peca.UnidadeMedida.LITROS
JG = Peca.UnidadeMedida.JOGOS

TIPO_VEICULO = {
    "C": Veiculo.TipoVeiculo.CARRO,
    "M": Veiculo.TipoVeiculo.MOTO,
    "T": Veiculo.TipoVeiculo.CAMINHAO,
}

# ----------------------------------------------------------------------------
# Dados base
# ----------------------------------------------------------------------------
PRIMEIROS_NOMES = [
    "Ana", "Bruno", "Carlos", "Daniela", "Eduardo", "Fernanda", "Gabriel",
    "Helena", "Igor", "Juliana", "Kleber", "Larissa", "Marcos", "Natália",
    "Otávio", "Patrícia", "Rafael", "Sandra", "Thiago", "Vanessa", "Wagner",
    "Aline", "Cláudio", "Diego", "Elaine", "Fábio", "Gustavo", "Heitor",
    "Isabela", "João", "Karina", "Leandro", "Mariana", "Nelson", "Olívia",
    "Paulo", "Renato", "Simone", "Tatiane", "Vinícius",
]
SOBRENOMES = [
    "Silva", "Santos", "Oliveira", "Souza", "Pereira", "Lima", "Costa",
    "Ferreira", "Rodrigues", "Almeida", "Nascimento", "Carvalho", "Araújo",
    "Ribeiro", "Martins", "Barbosa", "Rocha", "Gomes", "Moreira", "Cardoso",
    "Teixeira", "Cavalcante", "Dias", "Castro", "Campos", "Freitas", "Mendes",
    "Nunes", "Moura", "Pinto", "Vieira", "Monteiro", "Correia", "Lopes",
    "Batista", "Ramos", "Farias", "Azevedo", "Duarte", "Machado",
]
SUFIXOS_PJ = [
    "Transportes Ltda", "Auto Center Ltda", "Logística Ltda",
    "Distribuidora Ltda", "Agropecuária Ltda", "Construtora Ltda",
    "Comércio de Alimentos Ltda", "Serviços Ltda",
]
DOMINIOS = ["gmail.com", "hotmail.com", "outlook.com", "yahoo.com.br"]
DDDS = ["11", "14", "16", "17", "18", "19"]

CORES = ["Branco", "Prata", "Preto", "Cinza", "Vermelho", "Azul", "Verde", "Amarelo"]
PESOS_CORES = [26, 18, 22, 14, 8, 8, 2, 2]

# Quilometragem rodada por ano, por tipo de veículo
KM_POR_ANO = {"C": (8000, 16000), "M": (4000, 9000), "T": (40000, 90000)}

# marca -> [(modelo, tipo, ano_inicio, ano_fim)]   tipo: C=carro, M=moto, T=caminhão
# ano_fim None = ainda em produção
MODELOS = {
    "Fiat": [("Uno", "C", 2008, 2021), ("Palio", "C", 2008, 2017), ("Argo", "C", 2017, None),
             ("Mobi", "C", 2016, None), ("Strada", "C", 2008, None), ("Toro", "C", 2016, None),
             ("Siena", "C", 2008, 2016)],
    "Volkswagen": [("Gol", "C", 2008, 2023), ("Polo", "C", 2018, None), ("Voyage", "C", 2008, 2023),
                   ("Saveiro", "C", 2008, None), ("T-Cross", "C", 2019, None), ("Fox", "C", 2008, 2021),
                   ("Delivery 11.180", "T", 2008, None), ("Constellation 24.280", "T", 2008, None)],
    "Chevrolet": [("Onix", "C", 2013, None), ("Prisma", "C", 2008, 2019), ("S10", "C", 2008, None),
                  ("Celta", "C", 2008, 2015), ("Cruze", "C", 2012, None), ("Tracker", "C", 2013, None)],
    "Ford": [("Ka", "C", 2008, 2021), ("Fiesta", "C", 2008, 2019), ("EcoSport", "C", 2008, 2022),
             ("Ranger", "C", 2008, 2023), ("Cargo 2429", "T", 2008, None)],
    "Toyota": [("Corolla", "C", 2008, None), ("Hilux", "C", 2008, None), ("Etios", "C", 2012, 2021),
               ("Yaris", "C", 2018, None)],
    "Honda": [("Civic", "C", 2008, None), ("Fit", "C", 2008, 2021), ("HR-V", "C", 2015, None),
              ("CG 160", "M", 2016, None), ("Biz 125", "M", 2008, None), ("CB 300F", "M", 2022, None),
              ("Pop 110i", "M", 2015, None)],
    "Hyundai": [("HB20", "C", 2012, None), ("Creta", "C", 2017, None), ("i30", "C", 2009, 2017)],
    "Renault": [("Kwid", "C", 2017, None), ("Sandero", "C", 2008, None), ("Duster", "C", 2011, None),
                ("Logan", "C", 2008, None)],
    "Jeep": [("Renegade", "C", 2015, None), ("Compass", "C", 2016, None)],
    "Nissan": [("Kicks", "C", 2016, None), ("March", "C", 2011, 2021), ("Versa", "C", 2011, None)],
    "Peugeot": [("208", "C", 2013, None), ("2008", "C", 2015, None)],
    "Citroën": [("C3", "C", 2008, None), ("C4 Cactus", "C", 2018, None)],
    "Yamaha": [("Factor 150", "M", 2016, None), ("Fazer 250", "M", 2018, None),
               ("XTZ 150 Crosser", "M", 2014, None), ("NMax 160", "M", 2017, None),
               ("Lander 250", "M", 2008, None)],
    "Kawasaki": [("Ninja 400", "M", 2018, None), ("Z400", "M", 2019, None)],
    "Mercedes-Benz": [("Accelo 1016", "T", 2008, None), ("Atego 2430", "T", 2008, None),
                      ("Actros 2651", "T", 2012, None)],
    "Volvo": [("FH 540", "T", 2012, None), ("VM 270", "T", 2008, None)],
    "Scania": [("R 450", "T", 2012, None), ("P 310", "T", 2012, None)],
    "Iveco": [("Daily 70C17", "T", 2008, None), ("Tector 240E28", "T", 2008, None)],
}

# Ordem do fluxo natural de um orçamento (15 status)
STATUS_ORCAMENTO = [
    "Aberto", "Em análise", "Aguardando aprovação", "Aprovado", "Reprovado",
    "Aguardando peças", "Em execução", "Em teste", "Concluído",
    "Aguardando pagamento", "Pago", "Entregue", "Cancelado", "Expirado",
    "Retorno em garantia",
]

# (idade mínima do orçamento em dias, status possíveis, pesos)
# Orçamentos antigos já estão finalizados; os recentes estão em andamento.
FASES_STATUS = [
    (45, ["Entregue", "Pago", "Cancelado", "Reprovado", "Expirado"],
         [45, 25, 10, 12, 8]),
    (10, ["Entregue", "Pago", "Concluído", "Aguardando pagamento", "Reprovado",
          "Cancelado", "Retorno em garantia"],
         [35, 25, 10, 10, 8, 6, 6]),
    (-1, ["Aberto", "Em análise", "Aguardando aprovação", "Aprovado",
          "Aguardando peças", "Em execução", "Em teste", "Concluído"],
         [8, 12, 18, 14, 12, 18, 8, 10]),
]

# (nome, unidade, custo_min, custo_max, tipos, pacote_revisao, quantidades_possiveis)
# tipos / pacote_revisao: C=carro, M=moto, T=caminhão
# ATENÇÃO: Peca.custo e valor_venda têm max_digits=5, então o máximo é R$ 999,99.
CATALOGO_PECAS = [
    # --- Automóveis ---
    ("Óleo Motor 5W30 Sintético 1L", LT, 32, 48, "C", "C", (3, 4, 5)),
    ("Óleo Motor 10W40 Semissintético 1L", LT, 22, 34, "C", "", (3, 4, 5)),
    ("Filtro de Óleo", UN, 18, 40, "C", "C", (1,)),
    ("Filtro de Ar do Motor", UN, 25, 65, "C", "C", (1,)),
    ("Filtro de Combustível", UN, 28, 75, "C", "", (1,)),
    ("Filtro de Ar Condicionado (Cabine)", UN, 22, 55, "C", "C", (1,)),
    ("Vela de Ignição", UN, 18, 42, "C", "", (3, 4)),
    ("Jogo de Pastilhas de Freio Dianteiras", JG, 75, 160, "C", "", (1,)),
    ("Jogo de Lonas de Freio Traseiras", JG, 85, 170, "C", "", (1,)),
    ("Disco de Freio Dianteiro", UN, 110, 260, "C", "", (2,)),
    ("Correia Dentada", UN, 55, 130, "C", "", (1,)),
    ("Kit Correia Dentada com Tensor", JG, 260, 520, "C", "", (1,)),
    ("Correia Poly-V do Alternador", UN, 38, 95, "CT", "", (1,)),
    ("Bateria 60Ah", UN, 380, 560, "C", "", (1,)),
    ("Amortecedor Dianteiro", UN, 170, 360, "C", "", (2,)),
    ("Amortecedor Traseiro", UN, 120, 280, "C", "", (2,)),
    ("Pivô de Suspensão", UN, 45, 110, "C", "", (1, 2)),
    ("Terminal de Direção", UN, 38, 95, "C", "", (1, 2)),
    ("Bieleta da Barra Estabilizadora", UN, 28, 75, "C", "", (1, 2)),
    ("Rolamento de Roda Dianteiro", UN, 75, 190, "C", "", (1, 2)),
    ("Bobina de Ignição", UN, 110, 270, "C", "", (1,)),
    ("Sonda Lambda", UN, 140, 360, "C", "", (1,)),
    ("Bomba d'Água", UN, 85, 230, "C", "", (1,)),
    ("Válvula Termostática", UN, 32, 95, "C", "", (1,)),
    ("Radiador", UN, 280, 680, "C", "", (1,)),
    ("Fluido de Freio DOT 4 (1L)", LT, 24, 48, "CMT", "", (1,)),
    ("Aditivo de Radiador Concentrado (1L)", LT, 14, 32, "CT", "", (1, 2)),
    ("Lâmpada de Farol H4", UN, 18, 55, "CM", "", (1, 2)),
    ("Palheta do Limpador (par)", JG, 32, 85, "CT", "", (1,)),
    ("Kit de Embreagem", JG, 450, 700, "C", "", (1,)),
    ("Junta do Cabeçote", UN, 75, 210, "C", "", (1,)),
    ("Jogo de Juntas do Motor", JG, 140, 340, "C", "", (1,)),
    ("Bomba de Combustível", UN, 140, 390, "C", "", (1,)),
    # --- Motocicletas ---
    ("Óleo Motor 10W40 Moto 4T 1L", LT, 28, 44, "M", "M", (1,)),
    ("Filtro de Óleo Moto", UN, 12, 30, "M", "M", (1,)),
    ("Vela de Ignição Moto", UN, 14, 32, "M", "M", (1,)),
    ("Kit Relação (Corrente, Coroa e Pinhão)", JG, 110, 280, "M", "", (1,)),
    ("Jogo de Pastilhas de Freio Moto", JG, 28, 75, "M", "", (1,)),
    ("Pneu Traseiro Moto", UN, 190, 420, "M", "", (1,)),
    ("Bateria Moto 12V", UN, 130, 290, "M", "", (1,)),
    ("Cabo de Embreagem", UN, 18, 48, "M", "", (1,)),
    # --- Caminhões ---
    ("Óleo Motor 15W40 Diesel 1L", LT, 24, 40, "T", "T", (15, 20, 24, 30)),
    ("Filtro de Óleo Lubrificante Diesel", UN, 45, 120, "T", "T", (1, 2)),
    ("Filtro Separador de Combustível", UN, 55, 150, "T", "T", (1,)),
    ("Filtro de Ar Primário Caminhão", UN, 90, 240, "T", "T", (1,)),
    ("Bateria 150Ah", UN, 520, 700, "T", "", (1, 2)),
    ("Jogo de Lonas de Freio Caminhão", JG, 180, 420, "T", "", (1,)),
    ("Bomba d'Água Caminhão", UN, 260, 520, "T", "", (1,)),
    ("Lâmpada 24V", UN, 16, 42, "T", "", (1, 2)),
]


# ----------------------------------------------------------------------------
# Funções auxiliares
# ----------------------------------------------------------------------------
def dinheiro(valor):
    return Decimal(str(valor)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def slug(texto):
    ascii_ = unicodedata.normalize("NFKD", texto).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]", "", ascii_.lower())


def nome_pessoa():
    nome = f"{random.choice(PRIMEIROS_NOMES)} {random.choice(SOBRENOMES)}"
    if random.random() < 0.5:
        nome += f" {random.choice(SOBRENOMES)}"
    return nome[:50]


class Command(BaseCommand):
    help = "Popula o banco da oficina com dados de exemplo coerentes."

    def add_arguments(self, parser):
        parser.add_argument(
            "--limpar", action="store_true",
            help="Apaga os dados das tabelas da oficina antes de popular.",
        )
        parser.add_argument(
            "--seed", type=int, default=None,
            help="Semente aleatória (gera sempre os mesmos dados).",
        )

    @transaction.atomic
    def handle(self, *args, **opts):
        if opts["seed"] is not None:
            random.seed(opts["seed"])

        tabelas = (OrcamentoPeca, Orcamento, Veiculo, Peca, Cliente,
                   Mecanico, Marca, StatusOrcamento)  # ordem segura p/ FKs
        if opts["limpar"]:
            for modelo in tabelas:
                modelo.objects.all().delete()
        elif any(m.objects.exists() for m in tabelas):
            self.stdout.write(self.style.WARNING(
                "O banco já tem dados. Use --limpar para apagar e recriar."))
            return

        self.hoje = timezone.now().date()
        self.cpfs, self.placas, self.meta = set(), set(), {}

        marcas = self.criar_marcas()
        status = self.criar_status()
        self.criar_mecanicos()
        clientes = self.criar_clientes()
        veiculos = self.criar_veiculos(clientes, marcas)
        pecas = self.criar_pecas()
        self.criar_orcamentos(veiculos, pecas, status)

        self.stdout.write(self.style.SUCCESS("Banco populado com sucesso!"))
        for modelo in tabelas[::-1]:
            self.stdout.write(f"  {modelo.__name__}: {modelo.objects.count()}")

    # ------------------------------------------------------------------ util
    def cpf_unico(self):
        while True:
            n = [random.randint(0, 9) for _ in range(9)]
            if len(set(n)) == 1:
                continue
            for _ in range(2):
                soma = sum(d * p for d, p in zip(n, range(len(n) + 1, 1, -1)))
                resto = (soma * 10) % 11
                n.append(0 if resto == 10 else resto)
            cpf = "".join(map(str, n))
            if cpf not in self.cpfs:
                self.cpfs.add(cpf)
                return cpf

    def telefone(self, pode_faltar=False):
        if pode_faltar and random.random() < 0.05:
            return None
        return f"{random.choice(DDDS)}9{random.randint(60000000, 99999999)}"

    def placa(self, ano):
        letra = lambda: random.choice(string.ascii_uppercase)  # noqa: E731
        while True:
            if ano >= 2019 and random.random() < 0.8:   # padrão Mercosul
                p = f"{letra()}{letra()}{letra()}{random.randint(0, 9)}{letra()}{random.randint(0, 99):02d}"
            else:                                        # padrão antigo
                p = f"{letra()}{letra()}{letra()}{random.randint(0, 9999):04d}"
            if p not in self.placas:
                self.placas.add(p)
                return p

    # ------------------------------------------------------------- criadores
    def criar_marcas(self):
        return {nome: Marca.objects.create(nome=nome) for nome in MODELOS}

    def criar_status(self):
        return {d: StatusOrcamento.objects.create(descricao=d) for d in STATUS_ORCAMENTO}

    def criar_mecanicos(self):
        for _ in range(QTD_MECANICOS):
            Mecanico.objects.create(
                nome=nome_pessoa(), cpf=self.cpf_unico(), telefone=self.telefone(),
            )

    def criar_clientes(self):
        clientes = []
        sobrenomes_pj = random.sample(SOBRENOMES, QTD_CLIENTES_PJ)
        for i in range(QTD_CLIENTES):
            if i < QTD_CLIENTES_PJ:
                nome = f"{sobrenomes_pj[i]} {random.choice(SUFIXOS_PJ)}"[:50]
                email = f"contato@{slug(sobrenomes_pj[i])}.com.br"
                tipo = Cliente.TipoPessoa.JURIDICA
            else:
                nome = nome_pessoa()
                partes = nome.split()
                email = (f"{slug(partes[0])}.{slug(partes[-1])}"
                         f"{random.randint(1, 99)}@{random.choice(DOMINIOS)}")
                tipo = Cliente.TipoPessoa.FISICA
            clientes.append(Cliente.objects.create(
                nome=nome,
                email=email,
                cpf=self.cpf_unico(),   # o campo só comporta 11 dígitos (sem CNPJ)
                tipo=tipo,
                status=random.random() > 0.08,   # ~8% inativos
                telefone=self.telefone(pode_faltar=True),
            ))
        return clientes

    def criar_veiculos(self, clientes, marcas):
        ano_atual = self.hoje.year
        catalogo = {"C": [], "M": [], "T": []}
        for marca, modelos in MODELOS.items():
            for modelo, tipo, ini, fim in modelos:
                catalogo[tipo].append((marca, modelo, ini, fim or ano_atual))

        pj = [c for c in clientes if c.tipo == Cliente.TipoPessoa.JURIDICA]
        pf = [c for c in clientes if c.tipo == Cliente.TipoPessoa.FISICA]
        fila_pf = pf[:]
        random.shuffle(fila_pf)   # primeiro cada PF recebe um veículo, depois repete

        veiculos = []
        for _ in range(QTD_VEICULOS):
            tipo = random.choices(["C", "M", "T"], weights=[62, 25, 13])[0]
            marca, modelo, ini, fim = random.choice(catalogo[tipo])
            if tipo == "T" and pj:           # caminhão normalmente é de empresa
                dono = random.choice(pj)
            else:
                dono = fila_pf.pop() if fila_pf else random.choice(pf)

            ano_fab = random.randint(ini, min(fim, ano_atual))
            ano_modelo = ano_fab + random.choice([0, 0, 1])
            idade = max(1, ano_atual - ano_fab)
            km = int(random.randint(*KM_POR_ANO[tipo]) * idade * random.uniform(0.6, 1.1))

            v = Veiculo.objects.create(
                placa=self.placa(ano_modelo),
                marca=marcas[marca],
                modelo=modelo,
                proprietario=dono,
                quilometragem=km,
                tipo_veiculo=TIPO_VEICULO[tipo],
                status=bool(dono.status and random.random() > 0.05),
                ano_fabricacao=ano_fab,
                ano_modelo=ano_modelo,
                cor=random.choices(CORES, weights=PESOS_CORES)[0],
            )
            # criado_em é auto_now_add: espalha as datas por update
            v.criado_em = timezone.now() - timedelta(
                days=random.randint(0, 700), hours=random.randint(0, 23))
            Veiculo.objects.filter(pk=v.pk).update(criado_em=v.criado_em)
            v._t = tipo
            veiculos.append(v)
        return veiculos

    def criar_pecas(self):
        pecas = []
        for nome, un, cmin, cmax, tipos, revisao, qtds in CATALOGO_PECAS:
            custo = dinheiro(random.uniform(cmin, cmax))
            venda = dinheiro(custo * Decimal(str(round(random.uniform(1.35, 1.8), 2))))
            venda = min(venda, Decimal("999.99"))   # limite de max_digits=5

            if un == LT:
                minimo, maximo = 20, 100
            else:
                minimo = random.choice([3, 4, 5, 6, 8])
                maximo = minimo * random.choice([3, 4, 5])
            if random.random() < 0.2:                # ~20% com estoque baixo
                estoque = random.randint(0, minimo)
            else:
                estoque = random.randint(minimo + 1, maximo)

            p = Peca.objects.create(
                nome=nome, custo=custo, valor_venda=venda, estoque=estoque,
                estoque_minimo=minimo, estoque_maximo=maximo, unidade_medida=un,
            )
            self.meta[p.pk] = (tipos, revisao, qtds)
            pecas.append(p)
        return pecas

    @staticmethod
    def status_para(idade):
        for limite, nomes, pesos in FASES_STATUS:
            if idade > limite:
                return random.choices(nomes, weights=pesos)[0]

    def criar_orcamentos(self, veiculos, pecas, status):
        ativos = [v for v in veiculos if v.status]
        compat = {t: [p for p in pecas if t in self.meta[p.pk][0]] for t in "CMT"}
        itens = []

        for _ in range(QTD_ORCAMENTOS):
            veic = random.choice(ativos)
            tipo = veic._t

            # data entre o cadastro do veículo (ou 1 ano atrás) e hoje
            inicio = max(veic.criado_em.date(), self.hoje - timedelta(days=365))
            data = inicio + timedelta(days=random.randint(0, (self.hoje - inicio).days))
            idade = (self.hoje - data).days

            orc = Orcamento.objects.create(
                veiculo=veic, data_criacao=data,
                status=status[self.status_para(idade)],
            )

            possiveis = compat[tipo]
            revisao = [p for p in possiveis if tipo in self.meta[p.pk][1]]
            if revisao and random.random() < 0.4:    # 40% são revisão (óleo + filtros)
                escolhidas = revisao[:]
                extras = [p for p in possiveis if p not in escolhidas]
                escolhidas += random.sample(extras, random.randint(0, min(1, len(extras))))
            else:
                escolhidas = random.sample(possiveis, random.randint(1, min(5, len(possiveis))))

            for p in escolhidas:
                # valor_cobrado = valor UNITÁRIO cobrado (preço de venda com pequena variação)
                itens.append(OrcamentoPeca(
                    orcamento=orc,
                    peca=p,
                    quantidade=random.choice(self.meta[p.pk][2]),
                    valor_cobrado=dinheiro(
                        p.valor_venda * Decimal(str(round(random.uniform(0.95, 1.05), 2)))),
                ))

        OrcamentoPeca.objects.bulk_create(itens)