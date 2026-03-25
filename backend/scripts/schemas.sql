-- 1. Tabela de Usuários (Donos das contas e receptores dos alertas)
CREATE TABLE usuarios (
    id SERIAL PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    hash_senha VARCHAR(255) NOT NULL,
    telefone VARCHAR(20) NOT NULL
);

-- 2. Tabela de Pacientes 
CREATE TABLE pacientes (
    id SERIAL PRIMARY KEY,
    nome_completo VARCHAR(150) NOT NULL
);

-- 3. Tabela de Postos 
CREATE TABLE postos (
    id SERIAL PRIMARY KEY,
    nome_posto VARCHAR(150) UNIQUE NOT NULL,
    ultima_atualizacao TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- 4. Tabela Associativa: Usuário <-> Paciente (N:N)
CREATE TABLE usuario_paciente (
    id_usuario INT REFERENCES usuarios(id) ON DELETE CASCADE,
    id_paciente INT REFERENCES pacientes(id) ON DELETE CASCADE,
    PRIMARY KEY (id_usuario, id_paciente)
);

-- 5. Tabela Associativa: Paciente <-> Posto (N:N)
CREATE TABLE paciente_posto (
    id_paciente INT REFERENCES pacientes(id) ON DELETE CASCADE,
    id_posto INT REFERENCES postos(id) ON DELETE CASCADE,
    PRIMARY KEY (id_paciente, id_posto)
);

-- 6. Tabela de Agendamentos 
CREATE TABLE agendamentos (
    id SERIAL PRIMARY KEY,
    paciente_id INT REFERENCES pacientes(id) ON DELETE CASCADE,
    numero_solicitacao VARCHAR(50) UNIQUE NOT NULL,
    texto_completo TEXT NOT NULL, 
    notificado BOOLEAN DEFAULT FALSE,
    data_descoberta TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)