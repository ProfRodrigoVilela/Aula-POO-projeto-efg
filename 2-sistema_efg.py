<<<<<<< HEAD
# =====================================================================
# ESCOLA DO FUTURO DE GOIÁS (EFG) - SISTEMA INTEGRADO
# Desenvolvedores: Alunos do Técnico em Dev Web e Mobile II
# =====================================================================
#teste
# 1. Criamos a nossa "Fôrma" (Classe)
class Aluno:
    # O método __init__ é o CONSTRUTOR. Ele cria o objeto na memória.
    def __init__(self, nome_completo, matricula, curso_atual):
        # self refere-se ao objeto específico que está sendo criado agora
        self.nome = nome_completo       # Atributo
        self.registro = matricula       # Atributo
        self.curso = curso_atual        # Atributo
        self.presencas = 0              # Atributo que começa zerado por padrão

    # 2. Criamos uma Ação (Método) para o objeto executar
    def registrar_presenca(self):
        self.presencas += 1
        print(f"✔️ Presença confirmada para {self.nome}!")

    # 3. Método para mostrar os dados limpos no terminal
    def exibir_perfil(self):
        print("\n" + "="*30)
        print(f"  DADOS DO ESTUDANTE - EFG")
        print("="*30)
        print(f"Nome:       {self.nome}")
        print(f"Matrícula:  {self.registro}")
        print(f"Curso:      {self.curso}")
        print(f"Presenças:  {self.presencas}")
        print("="*30 + "\n")


# =====================================================================
# ÁREA DE EXECUÇÃO (Para testar se a fôrma funciona)
# =====================================================================
if __name__ == "__main__":
    print("Iniciando o Sistema Integrado EFG...")

    # Instanciando dois alunos reais (criando objetos)
    aluno_a = Aluno("Guilherme Silva", "EFG-2026-01", "Desenvolvimento Web II")
    aluno_b = Aluno("Beatriz Souza", "EFG-2026-02", "Desenvolvimento Web II")

    # Chamando os métodos
    aluno_a.exibir_perfil()
    
    # Registrando presenças na chamada de hoje
    aluno_a.registrar_presenca()
    aluno_a.registrar_presenca()
    
    # Exibindo o perfil atualizado
    aluno_a.exibir_perfil()
    aluno_b.exibir_perfil()
=======
# =====================================================================
# ESCOLA DO FUTURO DE GOIÁS (EFG) - SISTEMA INTEGRADO
# Desenvolvedores: Alunos do Técnico em Dev Web e Mobile II
# Aula: Introdução a Classes e Objetos em Python
# =====================================================================
# 1. DEFINIÇÃO DA CLASSE (A "Fôrma" ou "Molde")
class Aluno:
 # 2. O MÉTODO CONSTRUTOR (__init__)
    def __init__(self, nome_completo, matricula, curso_atual):

        self.nome = nome_completo
        self.registro = matricula
        self.curso = curso_atual
        self.presencas = 0
       
    def registrar_presencas(self):
            self.presencas += 1
            print(f"✔️Presença confirmada para{self.nome}")

    def exibir_perfil(self):
                print("\n" + "="*30)
                print(f" DADOS DO ESTUDANTE | EFG")
                print("="*30)
                print(f"Nome: {self.nome}")
                print(f"Matricula: {self.registro}")
                print(f"Presenças: {self.presencas}")
                print("="*30+ "\n")

if __name__ == "__main__":
    print("Iniciando o Sistema integrado EFG")

    aluno_a = Aluno("Guilherme Silva", "EFG-2026-01", "Dev Web II")
    aluno_b = Aluno("Luiz Souza", "EFG-2026-02", "Dev Web II")

    print(">>> Realizando chamada...")
    aluno_a.registrar_presencas()
    aluno_a.registrar_presencas()
    aluno_a.registrar_presencas()
    aluno_a.registrar_presencas()
    aluno_a.registrar_presencas()
    aluno_a.registrar_presencas()
    
    aluno_b.registrar_presencas()

    aluno_a.exibir_perfil()
    aluno_b.exibir_perfil()

#||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||
# Solução esperada para a classe Curso a ser incluída no arquivo:
class Curso:
    # Construtor da classe Curso
    def __init__(self, nome_curso, carga_horaria, turno):
        self.nome_curso = nome_curso          # Atributo: Nome do curso
        self.carga_horaria = carga_horaria    # Atributo: Carga horária total (int)
        self.turno = turno                    # Atributo: Turno (Noturno/Vespertino/Matutino)

    # Método para exibir os detalhes do curso de forma formatada
    def exibir_detalhes(self):
        print("\n" + "*" * 40)
        print(f"       DETALHES DO CURSO - EFG")
        print("*" * 40)
        print(f"Curso:         {self.nome_curso}")
        print(f"Carga Horária: {self.carga_horaria} horas")
        print(f"Turno:         {self.turno}")
        print("*" * 40 + "\n")

# Inclusão de teste esperada dentro do bloco "if __name__ == '__main__':"
if __name__ == "__main__":
    # (Mantém o código de teste dos alunos que fizemos no Live Code)
    print("\n--- TESTANDO A ENTIDADE CURSO DO SISTEMA ---")
    curso_web = Curso("Técnico em Desenvolvimento Web e Mobile II", 400, "Noturno")
    curso_web.exibir_detalhes()
                



        
>>>>>>> a451484f6cbd49ea8548146d4c8c1a78bc02e741
