"""
Questão 5 da P2 2.2026 - Disciplina de Algebra Linear
Professor: Maj.Hebert Azevedo
Aluno: Carlos de Mello Rodrigues Coelho
------------------------------------------

Como algoritmo utilizei 3 processos

1. Fiz a Fatoração QR, para obter q1 e q2 (base ortonormal do plano
   de w1 e w2)
2. calculei p(v) no plano formado por w1 e w2
3. calculei v' a partir de p e v pela relação do ponto médio
"""

import numpy as np


def imagem_espelhada(v, w1, w2):
    """
    Calcula a imagem espelhada de v em relação ao plano gerado por w1 e w2.
    v, w1 e w2 são vetores coluna (n, 1).
    """
    # garante vetores coluna (n, 1), mesmo se vierem como listas ou 1-D
    v = np.asarray(v, dtype=float).reshape(-1, 1)
    w1 = np.asarray(w1, dtype=float).reshape(-1, 1)
    w2 = np.asarray(w2, dtype=float).reshape(-1, 1)

    # FASE 1 - base ortonormal do plano via QR (Q com shape n x 2)
    A = np.hstack((w1, w2))
    Q, R = np.linalg.qr(A)

    # w1 e w2 paralelos: não definem um plano
    if abs(R[1, 1]) < 1e-12:
        raise ValueError("w1 e w2 são paralelos: não definem um plano.")

    # FASE 2 - projeção de v no plano: p = q1 (q1.v) + q2 (q2.v) = Q Q^T v
    p = Q @ (Q.T @ v)

    # FASE 3 - ponto médio: p = (v + v') / 2  =>  v' = 2p - v
    return 2 * p - v


if __name__ == "__main__":

    # coloque os numeros e tamanho do vetor que deseja testar aqui

    v = np.array([[2], [4], [5]], dtype=float)
    w1 = np.array([[1], [0], [1]], dtype=float)
    w2 = np.array([[0], [1], [0]], dtype=float)

    print("v  =", v.ravel())
    print("v' =", imagem_espelhada(v, w1, w2).ravel())
