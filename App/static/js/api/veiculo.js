import { exibirFiltroVeiculo, error} from './render.js'
// import { config } from './api.js'
const config = {
    method: 'GET',
    headers: {
    'Accept': 'application/json', // indica ao servidor que espero json como resposta
    //'X-Requested-With': 'XMLHttpRequest' // Identifica a chamada como AJAX no servidor 
    }
}

const listaVeiculos = document.getElementById('lista-veiculos')
const buscarMarca = document.getElementById('filtro-marca')
const buscarPlaca = document.getElementById('filtro-placa')


const urlMarca = (value) => `/api/veiculos/?marca=${value}`
const urlPlaca = (value) => `/api/veiculos/?placa=${value}`

buscarMarca.addEventListener('change', (event) => filtroVeiculo(event, urlMarca));
buscarPlaca.addEventListener('input', (event) => filtroVeiculo(event, urlPlaca));


async function filtroVeiculo(event, enderecoUrl) {
    const valor = event.target.value
    // const url = `/api/veiculos/?placa=${placa}`
    try {
        const response = await fetch(enderecoUrl(valor), config)
        if (!response.ok) {
            throw new Error(`Erro na requisição de veiculos: ${response.status}`)
        }
        const data = await response.json();
        const veiculos = data.resultado || []

        if (veiculos.length == 0) {
                error(listaVeiculos, "Nenhum veiculo encontrado")
                return
        }
        exibirFiltroVeiculo(listaVeiculos, veiculos)
    } catch (error) {
        console.error('Falha na comunicação AJAX:', error);
    }
}