
class No:
    def __init__(self, chave):
        self.chave = chave
        self.esquerda = None
        self.direita = None
        self.altura = 1

class ArvoreAVL:
    def __init__(self):
        self.raiz = None

    # ===============================================================
    # MÉTODOS AUXILIARES E ROTAÇÕES
    # ===============================================================

    def obter_altura(self, no):
        return no.altura if no else 0

    def obter_fator_balanceamento(self, no):
        return self.obter_altura(no.esquerda) - self.obter_altura(no.direita) if no else 0

    def _atualizar_altura(self, no):
        no.altura = 1 + max(self.obter_altura(no.esquerda), self.obter_altura(no.direita))

    def obter_no_valor_minimo(self, no):
        atual = no
        while atual.esquerda:
            atual = atual.esquerda
        return atual

    def _rotacao_direita(self, y):
        x = y.esquerda
        T2 = x.direita
        x.direita = y
        y.esquerda = T2
        self._atualizar_altura(y)
        self._atualizar_altura(x)
        return x

    def _rotacao_esquerda(self, x):
        y = x.direita
        T2 = y.esquerda
        y.esquerda = x
        x.direita = T2
        self._atualizar_altura(x)
        self._atualizar_altura(y)
        return y

    # ===============================================================
    # INSERÇÃO E DELEÇÃO COM BALANCEAMENTO
    # ===============================================================

    def inserir(self, chave):
        self.raiz = self._inserir_recursivo(self.raiz, chave)

    def _inserir_recursivo(self, no, chave):
        if not no:
            return No(chave)
        elif chave < no.chave:
            no.esquerda = self._inserir_recursivo(no.esquerda, chave)
        elif chave > no.chave:
            no.direita = self._inserir_recursivo(no.direita, chave)
        else:
            raise ValueError("Chave duplicada não permitida.")

        self._atualizar_altura(no)
        balance = self.obter_fator_balanceamento(no)

        # Casos de desbalanceamento
        if balance > 1 and chave < no.esquerda.chave:
            return self._rotacao_direita(no)
        if balance < -1 and chave > no.direita.chave:
            return self._rotacao_esquerda(no)
        if balance > 1 and chave > no.esquerda.chave:
            no.esquerda = self._rotacao_esquerda(no.esquerda)
            return self._rotacao_direita(no)
        if balance < -1 and chave < no.direita.chave:
            no.direita = self._rotacao_direita(no.direita)
            return self._rotacao_esquerda(no)

        return no

    def deletar(self, chave):
        self.raiz = self._deletar_recursivo(self.raiz, chave)

    def _deletar_recursivo(self, no, chave):
        if not no:
            return no

        if chave < no.chave:
            no.esquerda = self._deletar_recursivo(no.esquerda, chave)
        elif chave > no.chave:
            no.direita = self._deletar_recursivo(no.direita, chave)
        else:
            if not no.esquerda:
                return no.direita
            elif not no.direita:
                return no.esquerda
            temp = self.obter_no_valor_minimo(no.direita)
            no.chave = temp.chave
            no.direita = self._deletar_recursivo(no.direita, temp.chave)

        self._atualizar_altura(no)
        balance = self.obter_fator_balanceamento(no)

        # Casos de desbalanceamento após deletar
        if balance > 1 and self.obter_fator_balanceamento(no.esquerda) >= 0:
            return self._rotacao_direita(no)
        if balance > 1 and self.obter_fator_balanceamento(no.esquerda) < 0:
            no.esquerda = self._rotacao_esquerda(no.esquerda)
            return self._rotacao_direita(no)
        if balance < -1 and self.obter_fator_balanceamento(no.direita) <= 0:
            return self._rotacao_esquerda(no)
        if balance < -1 and self.obter_fator_balanceamento(no.direita) > 0:
            no.direita = self._rotacao_direita(no.direita)
            return self._rotacao_esquerda(no)

        return no

    # ===============================================================
    # BUSCAS
    # ===============================================================

    def encontrar_nos_intervalo(self, chave1, chave2):
        resultado = []
        self._buscar_intervalo(self.raiz, chave1, chave2, resultado)
        return resultado

    def _buscar_intervalo(self, no, chave1, chave2, resultado):
        if not no:
            return
        if chave1 < no.chave:
            self._buscar_intervalo(no.esquerda, chave1, chave2, resultado)
        if chave1 <= no.chave <= chave2:
            resultado.append(no.chave)
        if chave2 > no.chave:
            self._buscar_intervalo(no.direita, chave1, chave2, resultado)

    def obter_profundidade_no(self, chave):
        return self._buscar_profundidade(self.raiz, chave, 0)

    def _buscar_profundidade(self, no, chave, nivel):
        if not no:
            return -1
        if chave == no.chave:
            return nivel
        elif chave < no.chave:
            return self._buscar_profundidade(no.esquerda, chave, nivel + 1)
        else:
            return self._buscar_profundidade(no.direita, chave, nivel + 1)

    # ===============================================================
    # PERCURSOS E VISUALIZAÇÃO
    # ===============================================================

    def percurso_em_ordem(self, no=None, resultado=None):
        if resultado is None:
            resultado = []
        if no is None:
            no = self.raiz
        if no is None:
            return resultado
    
        if no.esquerda:
            self.percurso_em_ordem(no.esquerda, resultado)
            resultado.append(no.chave)
            if no.direita:
                self.percurso_em_ordem(no.direita, resultado)
        return resultado

    def imprimir_arvore(self, no=None, nivel=0, prefixo="Raiz: "):
        if no is None:
            no = self.raiz
        if no:
            print(" " * (nivel * 4) + prefixo + str(no.chave))
            if no.esquerda:
                self.imprimir_arvore(no.esquerda, nivel + 1, "E--- ")
            if no.direita:
                self.imprimir_arvore(no.direita, nivel + 1, "D--- ")


# --- Bloco de Teste e Demonstração da Atividade AVL ---
if __name__ == "__main__":
    arvore_avl = ArvoreAVL()
    
    print("\n--- ATIVIDADE PRÁTICA: ÁRVORE AVL ---")
    
    print("\n--- 1. Inserindo nós ---")
    chaves_para_inserir = [9, 5, 10, 0, 6, 11, -1, 1, 2]
    try:
        for chave in chaves_para_inserir:
            arvore_avl.inserir(chave)
        print("Inserção concluída (sem erros).")
    except Exception as e:
        print(f"\nERRO DURANTE A INSERÇÃO: {e}")

    print("\n--- 2. Deletando nós ---")
    try:
        chaves_para_deletar = [10, 11]
        for chave in chaves_para_deletar:
            arvore_avl.deletar(chave)
        print("Deleção concluída (sem erros).")
    except Exception as e:
        print(f"\nERRO DURANTE A DELEÇÃO: {e}")

    print("\n--- 3. Buscando nós no intervalo [1, 9] ---")
    try:
        nos_no_intervalo = arvore_avl.encontrar_nos_intervalo(1, 9)
        print(f"Nós encontrados: {sorted(nos_no_intervalo)}")
    except Exception as e:
        print(f"\nERRO DURANTE A BUSCA POR INTERVALO: {e}")

    print("\n--- 4. Calculando profundidade do nó 6 ---")
    try:
        profundidade = arvore_avl.obter_profundidade_no(6)
        if profundidade != -1:
            print(f"O nó 6 está no nível/profundidade: {profundidade}")
        else:
            print("O nó 6 não foi encontrado.")
    except Exception as e:
        print(f"\nERRO DURANTE O CÁLCULO DE PROFUNDIDADE: {e}")

    print("\n--- 5. Percurso em ordem ---")
    print(arvore_avl.percurso_em_ordem())

    print("\n--- 6. Estrutura da árvore ---")
    arvore_avl.imprimir_arvore()
