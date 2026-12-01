export function FormatarNumeros(){
    let cpf = document.querySelectorAll('.cpf')
    let telefone = document.querySelectorAll('.telefone')

    cpf.forEach(c => {
        let novo = c.textContent.slice(-4).padStart(11, "x")

        novo = novo.replace(/(\w{3})(\w)/, "$1.$2")
                    .replace(/([a-z]{3})(\w)/,"$1.$2")
                    .replace(/([a-zA-Z0-9]{3})(\d{2})/, "$1-$2")

        c.textContent = novo
    });

    telefone.forEach(t => {
        let novo = t.textContent
        novo = novo.replace(/(\d{2})/, "($1) ")
                    .replace(/(\d{5})/, "$1-")
                    
        t.textContent = novo
    })
}

FormatarNumeros()