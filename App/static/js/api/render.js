// Conceitos utilizados: ??, classList, Object.entries e desestruturação.
export function exibirFiltroCliente(element, dados) {
  element.textContent = "";
  // Instancia o fragmento em memória
  const fragment = document.createDocumentFragment();

  const linhas = dados.map((cliente) => {
    const tr = document.createElement("tr");
    const estilo = "h-15.5 text-[#18243D] font-normal even:bg-[#F8FAFD] even:border even:border-[#E3E8F0]";
    tr.setAttribute("class", estilo);
    tr.append(textoTD(cliente.nome));
    tr.append(textoTD(cliente.tipo));
    tr.append(textoTD(cliente.cpf, { css: "cpf text-[#1550E0] font-semibold" }));
    tr.append(textoTD(cliente.telefone, { css: "telefone" }));
    tr.append(statusTD(cliente.status, { ativo: "Ativo", inativo: "Inativo" }));
    tr.append(linkTD(cliente.id));
    return tr;
  });

  fragment.append(...linhas);
  element.appendChild(fragment);
}

export function exibirFiltroMecanico(element, dados) {
  element.textContent = "";
  // Instancia o fragmento em memória
  const fragment = document.createDocumentFragment();

  const linhas = dados.map((m) => {
    const tr = document.createElement("tr");
    const estilo = "h-15.5 text-[#18243D] font-normal even:bg-[#F8FAFD] even:border even:border-[#E3E8F0]";
    tr.setAttribute("class", estilo);
    tr.append(textoTD(m.nome));
    tr.append(textoTD(m.cpf, { css: "cpf text-[#1550E0] font-semibold" }));
    tr.append(textoTD(m.telefone, { css: "telefone" }));
    tr.append(linkTD(m.id));
    return tr;
  });

  fragment.append(...linhas);
  element.appendChild(fragment);
}

export function exibirFiltroPeca(element, dados) {
  element.textContent = "";
  // Instancia o fragmento em memória
  const fragment = document.createDocumentFragment();

  const linhas = dados.map((peca) => {
    const tr = document.createElement("tr");
    const estilo ="h-15.5 text-[#18243D] font-normal even:bg-[#F8FAFD] even:border even:border-[#E3E8F0]";
    tr.setAttribute("class", estilo);

    tr.append(textoTD(peca.nome));

    const unidade = { UN: "un.", L: "L", JG: "Jogos" }[peca.unidade_medida] || peca.unidade_medida || "";
    tr.append(textoTD(`${peca.estoque} ${unidade}`));
    tr.append(textoTD(formatarMoeda(peca.custo)));
    tr.append(textoTD(formatarMoeda(peca.valor_venda), { css: "font-bold" }));
    const estoqueBaixo = Number(peca.estoque) <= Number(peca.estoque_minimo)
    const situacao = estoqueBaixo ? false : true;
    const classeSituacao = estoqueBaixo
      ? "bg-[#FFF5E4] text-[#986117] font-semibold py-1 px-2.5 rounded-md"
      : "bg-[#EAF6EF] text-[#18794E] font-semibold py-1 px-2.5 rounded-md";

    tr.append(statusTD(situacao, { css: classeSituacao, ativo:"Normal", inativo: "Baixo" }));
    tr.append(linkTD(peca.id, "pecas"));
    return tr;
  });

  fragment.append(...linhas);
  element.appendChild(fragment);
}

export function exibirFiltroVeiculo(element, dados) {
  element.textContent = "";
  // Instancia o fragmento em memória
  const fragment = document.createDocumentFragment();

  const linhas = dados.map((v) => {
    const tr = document.createElement("tr");
    const estilo =
      "h-15.5 text-[#18243D] font-normal even:bg-[#F8FAFD] even:border even:border-[#E3E8F0]";
    tr.setAttribute("class", estilo);
    tr.append(textoTD(v.placa));
    tr.append(textoTD(`${v.nome_marca} ${v.modelo}`));
    tr.append(textoTD(v.cliente, { css: "text-[#1550E0] font-semibold" }));
    tr.append(textoTD(v.quilometragem, { aux: "km" }));
    tr.append(statusTD(v.status, { ativo: "Ativo", inativo: "Inativo" }));
    tr.append(linkTD(v.id));

    return tr;
  });
  fragment.append(...linhas);
  element.appendChild(fragment);
}

export function exibirFiltroOrcamento(element, dados) {
  element.textContent = "";
  // Instancia o fragmento em memória
  const fragment = document.createDocumentFragment();

  const linhas = dados.map((orcamento) => {
    const tr = document.createElement("tr");
    const estilo =
      "h-15.5 text-[#18243D] font-normal even:bg-[#F8FAFD] even:border even:border-[#E3E8F0]";
    tr.setAttribute("class", estilo);
    tr.append(textoTD(orcamento.cliente));
    tr.append(textoTD(orcamento.placa, { css: "text-[#1550E0] font-semibold" }));
    tr.append(textoTD(orcamento.data_criacao));
    tr.append(textoTD(orcamento.status_descricao || "Sem status"));
    tr.append(linkTD(orcamento.id));

    return tr;
  });

  fragment.append(...linhas);
  element.appendChild(fragment);
}

export function error(element, txt) {
  element.textContent = "";
  const tr = document.createElement("tr");
  tr.setAttribute("class", "flex px-[20px] py-[20px] justify-center w-full");
  tr.setAttribute("rowspan", "1");
  // Instancia o fragmento em memória
  const fragment = document.createDocumentFragment();

  const t1 = document.createElement("td");
  t1.textContent = txt;

  tr.appendChild(t1);
  element.appendChild(tr);
}
// Desestruturação de objeto com parametro
function textoTD(texto, { css, aux } = {}) {
  let conteudo;
  const td = document.createElement("td");
  td.classList.add("px-4");
  if (css != null && css !== "") {
    td.setAttribute("class", css);
  }
  
  if (texto == null || texto === "") {
    conteudo = "-";
  } else if (aux == null || aux === "") {
    conteudo = texto;
  } else {
    conteudo = `${texto} ${aux}`;
  }
  td.textContent = conteudo;
  return td;
}

function statusTD(texto, { ativo, inativo } = {}) {
  const td = document.createElement("td");
  const span = document.createElement("span");
  let css;
  let conteudo;

  if (texto == true) {
    css = "text-[#18794E] bg-[#EAF6EF] px-2.25 py-1 rounded-md";
    conteudo = ativo;
  }
  if (texto == false) {
    css = "text-[#B64242] bg-[#FDEDED] px-2.25 py-1 rounded-md";
    conteudo = inativo;
  }
  span.setAttribute("class", css);
  span.textContent = conteudo;
  td.append(span);
  return td;
}

function linkTD(id) {
  const link = {
    editar: { url: "editar", svg: "pencil.svg", alt: "editar" },
    apagar: { url: "excluir", svg: "trash.svg", alt: "apagar" },
  };
  const estilo = "flex items-center gap-3";
  const td = document.createElement("td");
  const div = document.createElement("div");
  div.setAttribute("class", estilo);

  const links = Object.entries(link).map(([key, value], indx) => {
    const estilo =
      "flex justify-center items-center p-2 rounded-[1000px] transition-all hover:bg-[#E3E8F0]";

    const a = document.createElement("a");
    a.setAttribute("class", estilo);
    // /veiculos/1/editar
    a.setAttribute("href", `/veiculos/${id}/${value.url}`);

    const img = document.createElement("img");
    img.setAttribute("src", `/static/assets/${value.svg}`);
    img.setAttribute("alt", "");

    a.append(img);
    return a;
  });
  div.append(...links);
  td.append(div);

  return td;
}

function formatarMoeda(valor) {
  if (valor == null || valor === "") return "-";
  return Number(valor).toLocaleString("pt-BR", { style: "currency", currency: "BRL" });
}