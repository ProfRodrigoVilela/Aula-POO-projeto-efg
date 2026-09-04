# =====================================================================
# ESCOLA DO FUTURO DE GOIÁS (EFG) - SISTEMA INTEGRADO
# Desenvolvedores: Alunos do Técnico em Dev Web e Mobile II
# =====================================================================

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
