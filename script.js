// Endereço da API Python (Flask)
// Aqui colocamos o endereço do sistema Python
const API_URL = "http://localhost:5000/itens";

// ao carregar a página, busca os itens e configura o formulário

document.addEventListener("DOMContentLoaded", () => {
  carregarItens();
  document.getElementById("form-cadastro").addEventListener("submit", cadastrarItem);
});


// [R] READ - Requisição GET para listar todos os itens
//  Aqui o sistema procura os objetos que já foram cadastrados
// e mostra tudo na tabela do site.
async function carregarItens() {
  try {

    // Vai até o nosso sistema buscar a lista de objetos cadastrados.
    const resposta = await fetch(API_URL); // GET é o método padrão do fetch
    const itens = await resposta.json();

 // Encontra a tabela onde queremos mostrar os objetos.
    const tabela = document.getElementById("tabela-itens");
    //aqui Apaga o que estava aparecendo antes para colocar a lista atualizada.
    tabela.innerHTML = ""; // Limpa a tabela antes de redesenhar

// Aqui o sistema vai olhando cada objeto da lista para colocar por na tabrela.
    itens.forEach(item => {
      const tr = document.createElement("tr");

// caso o objeto ainda estiver disponível, aparece a opção de devolver.
      // Se alguém já retirou, aparece o nome dessa pessoa.
      const botaoAcao = item.status === "Disponivel"
        ? `<button onclick="devolverItem(${item.id})">Devolver</button>`
        : `<span>Retirado por: <b>${item.retirado_por}</b></span>`;

 //aqui coloca as informações de cada objeto nos lugares certos da tabela.
  tr.innerHTML = `
        <td>${item.id}</td>
        <td>${item.titulo}</td>
        <td>${item.descricao || "-"}</td>
        <td>${item.local_encontrado}</td>
      <td>${item.data_encontro}</td>
      <td>${item.status}</td>
        <td>
          ${botaoAcao}
          <button onclick="deletarItem(${item.id})" style="background:#b91c1c;">Excluir</button>
        </td>
      `;
    // 
      tabela.appendChild(tr);
    });
    } catch (erro) {
   // aqui é se não conseguir buscar os objetos, mostra uma mensagem avisando onde aconteceu um erro.
    console.error("Erro ao conectar com a API Python:", erro);
  }
}
  

// [C] CREATE - Requisição POST enviando JSON para cadastrar
//Essa parte serve para cadastrar os objetos que foram encontrados.
async function cadastrarItem(evento) {
  //este comando vai Evita que a página atualize sozinha quando clicamos no botão de cadastrar.
  evento.preventDefault(); //impede o recarregamento da página.

//aqui vai Pegar tudo que a pessoa escreveu nos campos do formulário e coloca em um objeto JS.
  const novoItem = {
    titulo: document.getElementById("titulo").value,
    descricao: document.getElementById("descricao").value,
    local_encontrado: document.getElementById("local_encontrado").value,
    data_encontro: document.getElementById("data_encontro").value
};
// aqui vai mandar as informações para o nosso sistema guardar o novo objeto.
  const resposta = await fetch(API_URL, {
     method: "POST",
     headers: { "Content-Type": "application/json" },
     body: JSON.stringify(novoItem) // Converte objeto JS para texto JSON
});
//nessa linha se tudo der certo, limpa os campos e mostra a lista atualizada.
 if  (resposta.ok) {
    document.getElementById("form-cadastro").reset();
    carregarItens(); // Atualiza a lista na tela

 } else {
// Se não conseguir cadastrar, aparece uma mensagem explicando o erro.
  const erro = await resposta.json();
  alert("Erro ao cadastrar: " + erro.erro);
 }
}
//Update - Requisição  PUT para Registar dvolução
// Aqui registramos quando alguém aparece para buscar um objeto perdido.
async function devolverItem(id) {
   // Pergunta o nome da pessoa que está retirando o objeto.  
    const nomePessoa = prompt("Digite o nome de quem esté retirando o item: ");
    //aqui vai Cancelar a ação se nenhum nome for informado.
        if (!nomePessoa) return;
    // essas linhas Enviam o nome para atualizar as informações do Item.
    const representa = await fetch(`${API_URL}/${API_URL}/${id}/devolver`, {
  mathod: "PUT",
  headers: { "Content-Type": "application/json"},
  boby: JSON.stringify({ Retirado_por: nomepessoa})
    });
    if (resposta.ok){
    carregarItens();
    }else { 
        alert("ERRO ao registar devolução.");
   
    } 
} 

//[D] DELETE - Reqisição DELETE PARA apagar um registro
async function deletarItem(id ){

  // vai Pergunta se a pessoa realmente deseja excluir o item.
if (!confirm ("tem Certeza que deseja exluir este registro?")) return;
const resposta = await fetch('${API_URL}/${id}',{
   method: "DELETE"
});
//carregar itens a tabela depois que o item for excluído.
if(resposta.ok){
carregarItens();

}else{
// aqui vai mostra um aviso se não conseguir excluir o item.
alert("Erro ao exluir item.");
}
}