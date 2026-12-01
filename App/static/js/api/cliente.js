import { exibirFiltroCliente, error} from './render.js'
import { FormatarNumeros } from '../main.js'
const config = {
    method: 'GET',
    headers: {
    'Accept': 'application/json', // indica ao servidor que espero json como resposta
    'X-Requested-With': 'XMLHttpRequest' // Identifica a chamada como AJAX no servidor 
    }
}

const buscarNome = document.getElementById('filtro-nome')
const buscarAtivo = document.getElementById('filtro-ativo')
const listaClientes = document.getElementById('lista-clientes')

buscarNome.addEventListener('input',(event) => filtroCliente(event, urlNome));

const urlNome = (value) => `/api/clientes/?nome=${value}`
const urlAtivo = (value) => `/api/veiculos/?ativo=${value}`

async function filtroCliente(event, enderecoUrl) {
    const valor = event.target.value

    try {
        const response = await fetch(enderecoUrl(valor), config)
        if (!response.ok) {
            throw new Error(`Erro na requisição de clientes: ${response.status}`)
        }
        const data = await response.json()
        const clientes = data.resultado || []
        if (clientes.length == 0) {
            error(listaClientes, "Nenhum cliente encontrado")
            return
        }
        console.log(clientes)
        exibirFiltroCliente(listaClientes, clientes)
        FormatarNumeros()
    } catch (error) {
        console.log("O que deu errado: ", error)
    }
    
}

// filtroCliente();