import { exibirFiltroMecanico, error as exibirErro } from './render.js'
import { FormatarNumeros } from '../main.js'

const config = {
    method: 'GET',
    headers: { 'Accept': 'application/json', 'X-Requested-With': 'XMLHttpRequest' }
}

const buscarNome = document.getElementById('filtro-nome')
const listaMecanicos = document.getElementById('lista-mecanicos')

buscarNome?.addEventListener('input', (event) => filtroMecanico(event))

const urlNome = (value) => `/api/mecanico/?nome=${encodeURIComponent(value)}`

async function filtroMecanico(event) {
    try {
        const response = await fetch(urlNome(event.target.value), config)
        if (!response.ok) {
            throw new Error(`Erro na requisicao de mecanicos: ${response.status}`)
        }

        const data = await response.json()
        const mecanicos = data.resultado || []
        if (mecanicos.length === 0) {
            exibirErro(listaMecanicos, 'Nenhum mecanico encontrado')
            return
        }
        exibirFiltroMecanico(listaMecanicos, mecanicos)
        FormatarNumeros()
    } catch (err) {
        console.error('Falha ao buscar mecanicos:', err)
        exibirErro(listaMecanicos, 'Nao foi possivel carregar os mecanicos')
    }
}
