class Aluno:
    # 1. ATRIBUTO DE CLASSE: Compartilhado por todas as instâncias da classe.
    # Serve para manter um registro global de matrículas da escola.
    total_alunos = 0
    # O método construtor __init__ inicializa os dados ao criar o objeto
    def __init__(self, nome_completo, nota_inicial):
        # 2. ATRIBUTOS DE INSTÂNCIA (Públicos e Privados)
        self.nome = nome_completo         # Atributo Público: Livre acesso
                # O prefixo '__' (dois underlines) torna o atributo PRIVADO (Encapsulado).
        # Ele não pode ser lido ou alterado diretamente de fora da classe!
        self.__nota = 0.0                 # Inicializa internamente
                # Usamos o nosso método de validação seguro para atribuir a nota de entrada
        self.nota = nota_inicial          # Chama o setter automaticamente!
        # Toda vez que um Aluno é criado, somamos 1 ao contador global da escola
        Aluno.total_alunos += 1
        print(f"📢 [MATRÍCULA]: {self.nome} matriculado com sucesso no sistema!")
    # 3. GETTER (Decorador @property): Permite ler o atributo privado de forma limpa
    @property
    def nota(self):
        return self.__nota
    # 4. SETTER (Decorador @nota.setter): Protege e valida a gravação do dado privado
    @nota.setter
    def nota(self, novo_valor):
        # Regra de negócio: Notas escolares devem estar obrigatoriamente entre 0.0 e 10.0
        if 0.0 <= novo_valor <= 10.0:
            self.__nota = novo_valor
        else:
            print(f"❌ [ERRO]: Nota {novo_valor} inválida para {self.nome}! Mantendo a nota anterior: {self.__nota}")

    # Método de instância comum
    def exibir_ficha(self):
        print("-" * 45)
        print(f"ESTUDANTE EFG: {self.nome}")
        print(f"NOTA FINAL:    {self.nota}")  # Acessa através do getter (@property)
        print("-" * 45)


# =====================================================================
# ÁREA DE EXECUÇÃO (Teste em Laboratório)
# =====================================================================
if __name__ == "__main__":
    print("--- SISTEMA INTEGRADO EFG: MÓDULO ALUNOS ---")
    print(f"Alunos no sistema antes do início da aula: {Aluno.total_alunos}")

    # Instanciando dois estudantes na memória
    aluno_1 = Aluno("Guilherme Silva", 8.5)
    aluno_2 = Aluno("Beatriz Souza", 9.0)

    # Exibindo os dados iniciais
    aluno_1.exibir_ficha()
    aluno_2.exibir_ficha()

    # Tentando burlar o sistema e lançar uma nota errada de fora da classe
    print("\n--- TESTE DE SEGURANÇA (ENCAPSULAMENTO) ---")
    
    # Tentativa 1: Alterar diretamente o atributo privado (Não vai funcionar!)
    aluno_1.__nota = 25.0  # O Python gera uma nova variável dinâmica na memória, mas não altera a real __nota do objeto
    print(f"Nota lida via property após tentativa direta: {aluno_1.nota}") # Mantém 8.5!

    #TESTE
    
    # Tentativa 2: Alterar pelo setter passando uma nota impossível
    aluno_1.nota = 15.0    # O setter intercepta o valor inválido e rejeita
    aluno_1.nota = 9.8     # O setter aceita, pois está dentro da faixa válida (0 a 10)

    # Exibindo ficha final com dados validados
    aluno_1.exibir_ficha()
    
    # Exibindo o contador global de alunos da EFG
    print(f"Total geral de alunos ativos na base de dados: {Aluno.total_alunos}")

