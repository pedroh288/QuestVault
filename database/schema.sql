-- Versão 1 do esquema (PRAGMA user_version). Ao mudar este arquivo,
-- atualize VERSAO_ESQUEMA e a migração em connection.py.

-- DISCIPLINAS
CREATE TABLE IF NOT EXISTS materias (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL UNIQUE
);


-- CONTEÚDOS
CREATE TABLE IF NOT EXISTS conteudos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    materia_id INTEGER NOT NULL,
    nome TEXT NOT NULL,

    FOREIGN KEY (materia_id)
        REFERENCES materias(id),

    UNIQUE (materia_id, nome)
);


-- QUESTÕES
CREATE TABLE IF NOT EXISTS questoes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    conteudo_id INTEGER NOT NULL,
    enunciado TEXT NOT NULL,

    dificuldade INTEGER NOT NULL
        CHECK (dificuldade BETWEEN 1 AND 5),

    tipo TEXT NOT NULL
        CHECK (tipo IN ('multipla_escolha', 'verdadeiro_falso')),

    fonte TEXT,
    prova TEXT,
    ano INTEGER,
    especificacao TEXT,

    resolucao TEXT,

    criada_em DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY (conteudo_id)
        REFERENCES conteudos(id)
);


-- ALTERNATIVAS
CREATE TABLE IF NOT EXISTS alternativas (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    questao_id INTEGER NOT NULL,
    letra TEXT NOT NULL,
    texto TEXT NOT NULL,
    correta INTEGER NOT NULL
        CHECK (correta IN (0, 1)),

    FOREIGN KEY (questao_id)
        REFERENCES questoes(id)
        ON DELETE CASCADE,

    UNIQUE (questao_id, letra)
);


-- TENTATIVAS
CREATE TABLE IF NOT EXISTS tentativas (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    questao_id INTEGER NOT NULL,
    -- Preenchido só quando a resposta é dada em um quiz ou simulado (ADR-004)
    simulado_questao_id INTEGER UNIQUE,
    resposta TEXT,
    acertou INTEGER NOT NULL
        CHECK (acertou IN (0, 1)),

    observacao TEXT,

    respondida_em DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY (questao_id)
        REFERENCES questoes(id),

    -- Chave dupla: a tentativa e a posição precisam ser da mesma questão
    FOREIGN KEY (simulado_questao_id, questao_id)
        REFERENCES simulado_questoes(id, questao_id)
);


-- MOTIVOS DE ERRO POR TENTATIVA
CREATE TABLE IF NOT EXISTS tentativa_erros (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    tentativa_id INTEGER NOT NULL,

    categoria TEXT NOT NULL
        CHECK (
            categoria IN (
                'conceito',
                'formula',
                'calculo',
                'interpretacao',
                'atencao',
                'estrategia',
                'chute'
            )
        ),

    FOREIGN KEY (tentativa_id)
        REFERENCES tentativas(id)
        ON DELETE CASCADE,

    UNIQUE (tentativa_id, categoria)
);


-- SIMULADOS
CREATE TABLE IF NOT EXISTS simulados (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,

    modo TEXT NOT NULL
        CHECK (modo IN ('treino', 'simulado')),

    criado_em DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    finalizado_em DATETIME
);


-- QUESTÕES DOS SIMULADOS
CREATE TABLE IF NOT EXISTS simulado_questoes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    simulado_id INTEGER NOT NULL,
    questao_id INTEGER NOT NULL,
    ordem INTEGER NOT NULL,

    FOREIGN KEY (simulado_id)
        REFERENCES simulados(id)
        ON DELETE CASCADE,

    FOREIGN KEY (questao_id)
        REFERENCES questoes(id),

    UNIQUE (simulado_id, questao_id),
    UNIQUE (simulado_id, ordem),
    UNIQUE (id, questao_id)
);


-- ÍNDICES
CREATE INDEX IF NOT EXISTS idx_conteudos_materia
ON conteudos(materia_id);

CREATE INDEX IF NOT EXISTS idx_questoes_conteudo
ON questoes(conteudo_id);

CREATE INDEX IF NOT EXISTS idx_alternativas_questao
ON alternativas(questao_id);

-- No máximo uma alternativa correta por questão (RN-007)
CREATE UNIQUE INDEX IF NOT EXISTS idx_alternativas_correta
ON alternativas(questao_id) WHERE correta = 1;

CREATE INDEX IF NOT EXISTS idx_tentativas_questao
ON tentativas(questao_id);

CREATE INDEX IF NOT EXISTS idx_tentativa_erros_tentativa
ON tentativa_erros(tentativa_id);

CREATE INDEX IF NOT EXISTS idx_simulado_questoes_simulado
ON simulado_questoes(simulado_id);
