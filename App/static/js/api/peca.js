import { exibirFiltroPeca, error } from './render.js'

const config = {
    method: 'GET',
    headers: { 'Accept': 'application/json', 'X-Requested-With': 'XMLHttpRequest' }
}

const buscarNome = document.getElementById('filtro-nome')
const listaPecas = document.getElementById('lista-pecas')

buscarNome?.addEventListener('input', (event) => filtroPeca(event))

const urlNome = (value) => `/api/peca/?nome=${encodeURIComponent(value)}`

async function filtroPeca(event) {
    try {
        const response = await fetch(urlNome(event.target.value), config)
        if (!response.ok) {
            throw new Error(`Erro na requisição de peças: ${response.status}`)
        }

        const data = await response.json()
        const pecas = data.resultado || []
        if (pecas.length === 0) {
            error(listaPecas, 'Nenhuma peça encontrada')
            return
        }
        exibirFiltroPeca(listaPecas, pecas)
    } catch (err) {
        console.error('Falha ao buscar peças:', err)
        error(listaPecas, 'Não foi possível carregar as peças')
    }
}
