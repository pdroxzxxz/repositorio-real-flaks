lista_curso = [
    {"id": 1, "nome": "Tecnico em Informatica",
     "area": "Informacao e Comunicaçao"},
    {"id": 2, "nome": "Tecnico em Administração",
     "area": "Gestão e negócios"},
    {"id": 3, "nome": "Tecnico em Eletrotecnica",
     "area": "Controle e Processos Industriais"},
]

def listar():
    return lista_curso

def cadastrar(nome, area):
    # Sem banco de dados: o novo id é o id do último aluno + 1
    if len(lista_curso) == 0:
        novo_id = 1
    else:
        ultimo = lista_curso[-1]
        novo_id = ultimo["id"] + 1
    curso = {"id": novo_id, "nome": nome, "area" : area}
    lista_curso.append(curso)
    return curso


def buscar(id_curso):
    # Procura na lista o registro com o id informado
    for curso in lista_curso:
        if curso["id"] == id_curso:
            return curso
    return None


def editar(id_curso, nome, area):
    curso = buscar(id_curso)
    if curso is not None:
        curso["nome"] = nome
        curso["area"] = area
    return curso