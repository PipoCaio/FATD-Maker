let bancoMilitares = JSON.parse(localStorage.getItem('banco_militares')) || [];

function mostrarToast(mensagem, tipo = 'sucesso') {
    const container = document.getElementById('toast-container');
    const toast = document.createElement('div');

    let icone = '🔹';
    if (tipo === 'sucesso') icone = '✅';
    if (tipo === 'erro') icone = '❌';
    if (tipo === 'aviso') icone = '⚠️';

    toast.className = `toast ${tipo}`;
    toast.innerHTML = `<span>${icone}</span> <span>${mensagem}</span>`;
    
    container.appendChild(toast);


    setTimeout(() => {
        toast.classList.add('saindo');
        setTimeout(() => toast.remove(), 300);
    }, 3500);
}

function alternarTela() {
    const telaPrin = document.getElementById('tela-principal');
    const telaBanco = document.getElementById('tela-banco');
    const btn = document.getElementById('btn-mudar-tela');

    if (telaPrin.style.display !== 'none') {
        telaPrin.style.display = 'none';
        telaBanco.style.display = 'block';
        btn.innerHTML = '⬅'; 
        atualizarTabela(); 
    } else {
        telaPrin.style.display = 'block';
        telaBanco.style.display = 'none';
        btn.innerHTML = '➔';
    }
}

function adicionarAoBanco() {
    const pg = document.getElementById('add_pg').value.trim();
    const num = document.getElementById('add_num').value.trim();
    const nome = document.getElementById('add_nome').value.trim();
    const idt = document.getElementById('add_idt').value.trim();

    if(!num || !nome) {
        mostrarToast("Preencha ao menos o Número e o Nome!", "aviso");
        return;
    }

    const indexExistente = bancoMilitares.findIndex(m => m.num === num);

    if (indexExistente !== -1) {
        const desejaAtualizar = confirm(`Já existe um militar com o Nº ${num} cadastrado.\n\nDeseja substituir os dados antigos pelos novos?`);
        if (desejaAtualizar) {
            bancoMilitares[indexExistente] = { pg: pg, num: num, nome: nome, idt: idt };
            localStorage.setItem('banco_militares', JSON.stringify(bancoMilitares));
            limparCamposAdd();
            atualizarTabela();
            mostrarToast("Cadastro atualizado com sucesso!");
        }
        return; 
    }

    bancoMilitares.push({ pg: pg, num: num, nome: nome, idt: idt });
    localStorage.setItem('banco_militares', JSON.stringify(bancoMilitares));
    
    limparCamposAdd();
    atualizarTabela();
    mostrarToast("Militar cadastrado com sucesso!");
}

function limparCamposAdd() {
    document.getElementById('add_pg').value = '';
    document.getElementById('add_num').value = '';
    document.getElementById('add_nome').value = '';
    document.getElementById('add_idt').value = '';
}

function removerDoBanco(index) {
    if(confirm("Tem certeza que deseja excluir este militar do banco local?")) {
        bancoMilitares.splice(index, 1);
        localStorage.setItem('banco_militares', JSON.stringify(bancoMilitares));
        atualizarTabela();
        mostrarToast("Militar removido do banco.", "erro");
    }
}

function atualizarTabela(listaParaExibir = bancoMilitares) {
    const tbody = document.getElementById('corpo-tabela');
    tbody.innerHTML = ''; 

    if (listaParaExibir.length === 0) {
        tbody.innerHTML = `<tr><td colspan="5" style="text-align:center; opacity:0.5; font-style:italic; padding:20px;">Nenhum militar encontrado...</td></tr>`;
        return;
    }

    listaParaExibir.forEach((militar, index) => {
        const indexOriginal = bancoMilitares.findIndex(m => m.num === militar.num);
        
        const tr = document.createElement('tr');
        tr.innerHTML = `
            <td><strong>${militar.pg}</strong></td>
            <td>${militar.num}</td>
            <td>${militar.nome}</td>
            <td>${militar.idt}</td>
            <td style="text-align: center;">
                <button class="btn-excluir" onclick="removerDoBanco(${indexOriginal})">🗑️</button>
            </td>
        `;
        tbody.appendChild(tr);
    });
}

function filtrarTabela() {
    const termoBusca = document.getElementById('busca-militar').value.toLowerCase().trim();
    
    const resultadoFiltro = bancoMilitares.filter(militar => {
        const nomeMilitar = militar.nome.toLowerCase();
        const numMilitar = militar.num.toLowerCase();
        return nomeMilitar.includes(termoBusca) || numMilitar.includes(termoBusca);
    });

    atualizarTabela(resultadoFiltro);
}

document.getElementById('N_aluno').addEventListener('input', function(e) {
    const numeroDigitado = e.target.value.trim();
    const militarEncontrado = bancoMilitares.find(m => m.num === numeroDigitado);
    
    if (militarEncontrado) {
        document.getElementById('nome_aluno').value = militarEncontrado.nome;
        document.getElementById('idt_aluno').value = militarEncontrado.idt;
        mostrarToast(`Dados do Aluno Nº ${numeroDigitado} carregados!`, "sucesso");
    }
});

window.onload = function() {
    const camposFixos = [
        'dataDDMESAA', 'posto_grad_part', 'idt_part', 'nome_part',
        'dia2D', 'nome_sgte', 'posto_grad_sgte', 'nome_instr_chef', 'posto_grad_instr_chef'
    ];
    camposFixos.forEach(id => {
        const input = document.getElementById(id);
        if (input) {
            const valorSalvo = localStorage.getItem(id);
            if (valorSalvo) input.value = valorSalvo;
            input.addEventListener('input', () => localStorage.setItem(id, input.value));
        }
    });
};


async function enviar() {
    const btnGerar = document.getElementById("btn-gerar-doc");
    
    try {
        const dados = {
            dataDDMESAA: document.getElementById("dataDDMESAA").value,
            Nproc: document.getElementById("Nproc").value,
            N_aluno: document.getElementById("N_aluno").value,
            idt_aluno: document.getElementById("idt_aluno").value,
            nome_aluno: document.getElementById("nome_aluno").value,
            posto_grad_part: document.getElementById("posto_grad_part").value,
            idt_part: document.getElementById("idt_part").value,
            nome_part: document.getElementById("nome_part").value,
            motivo: document.getElementById("motivo").value,
            dia2D: document.getElementById("dia2D").value,
            nome_sgte: document.getElementById("nome_sgte").value,
            posto_grad_sgte: document.getElementById("posto_grad_sgte").value,
            nome_instr_chef: document.getElementById("nome_instr_chef").value,
            posto_grad_instr_chef: document.getElementById("posto_grad_instr_chef").value
        };

        if (!dados.dataDDMESAA || !dados.dia2D) {
            mostrarToast("Por favor, preencha as duas datas regulamentares.", "aviso");
            return;
        }

        btnGerar.innerText = "Processando Template...";
        btnGerar.style.opacity = "0.7";
        btnGerar.disabled = true;

        const sucesso = await pywebview.api.gerar_documento(dados);
        
        if (sucesso) {
            mostrarToast("Documento do processo gerado com sucesso!", "sucesso");
        } else {
            mostrarToast("Erro ao gerar. Verifique o arquivo template ou feche o Word.", "erro");
        }
        
    } catch (error) {
        console.error(error);
        mostrarToast("Erro crítico de comunicação com a API Desktop.", "erro");
    } finally {
        btnGerar.innerText = "Gerar Documento";
        btnGerar.style.opacity = "1";
        btnGerar.disabled = false;
    }
}