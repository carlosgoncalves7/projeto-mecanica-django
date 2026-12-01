import { exibirFiltroOrcamento, error } from './render.js'

const config = {
    method: 'GET',
    headers: { 'Accept': 'application/json', 'X-Requested-With': 'XMLHttpRequest' }
}

const buscarCliente = document.getElementById('filtro-nome')
const listaOrcamentos = document.getElementById('lista-orcamentos')

buscarCliente?.addEventListener('input', (event) => filtroOrcamento(event))

const urlCliente = (value) => `/api/orcamento/?nome=${encodeURIComponent(value)}`

async function filtroOrcamento(event) {
    try {
        const response = await fetch(urlCliente(event.target.value), config)
        if (!response.ok) {
            throw new Error(`Erro na requisição de orçamentos: ${response.status}`)
        }

        const data = await response.json()
        console.log(data)
        const orcamentos = data.resultado || []
        if (orcamentos.length === 0) {
            error(listaOrcamentos, 'Nenhum orçamento encontrado')
            return
        }
        exibirFiltroOrcamento(listaOrcamentos, orcamentos)
    } catch (err) {
        console.error('Falha ao buscar orçamentos:', err)
        error(listaOrcamentos, 'Não foi possível carregar os orçamentos')
    }
}
