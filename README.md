# Descarte Certo ♻️

Projeto desenvolvido na UNIVESP para auxiliar cidadãos a encontrarem pontos de coleta de resíduos de forma prática e organizada.

## 🚀 Funcionalidades
- Cadastro de pontos de coleta
- Consulta de resíduos aceitos em cada ponto
- Busca por localização
- Interface simples e intuitiva

## 🛠️ Tecnologias
- Django 6.1.2
- SQLite (banco de dados inicial)
- HTML/CSS (templates)

## 📦 Instalação
Clone o repositório:

git clone https://github.com/BrunoMariano2797/DescarteCerto.git
cd DescarteCerto
Crie o ambiente virtual e instale dependências:

python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
Execute as migrações e inicie o servidor:

python manage.py migrate
python manage.py runserver

## Analytics de resíduos sólidos

A página **Analytics** reproduz os sete infográficos públicos de quantitativos
da SP Regula com gráficos e indicadores HTML. Para refazer a extração e atualizar
os metadados dos infográficos publicados, execute:

```bash
python manage.py etl_spregula_analytics
```

O ETL baixa a página pública, identifica os sete infográficos e gera
`pontos/static/pontos/data/spregula_analytics.json`. Como a fonte publica os
valores em imagens (sem planilha ou API de dados), os números foram transcritos
dos próprios infográficos e são apresentados com a atribuição à SP Regula.

## Azure SQL e deploy na Vercel

O SQLite local (`db.sqlite3`) é usado apenas quando nenhuma configuração de banco
remoto está definida. Para conectar ao Azure SQL, configure estas variáveis de
ambiente localmente ou em **Vercel → Project → Settings → Environment Variables**:

| Variável | Valor |
| --- | --- |
| `AZURE_SQL_SERVER` | Host do servidor, por exemplo `sql-datascience-lab.database.windows.net` |
| `AZURE_SQL_DATABASE` | Nome do banco, por exemplo `SQL-Lab` |
| `AZURE_SQL_USER` | Usuário SQL fornecido pelo Azure |
| `AZURE_SQL_PASSWORD` | Senha SQL |
| `AZURE_SQL_PORT` | Opcional; padrão `1433` |

Não salve a senha ou outras credenciais no repositório. O projeto usa o backend
`mssql-django` com o driver `mssql-python` e conexão criptografada. Após configurar
as variáveis, instale as dependências e aplique as migrações em um ambiente que
tenha acesso ao Azure SQL:

```bash
python -m pip install -r requirements.txt
python manage.py migrate
```

Também é possível usar um banco PostgreSQL remoto via `DATABASE_URL`. Na Vercel,
configure `DATABASE_URL` ou todas as variáveis `AZURE_SQL_*` antes de fazer o
deploy; se ambos estiverem configurados, Azure SQL tem prioridade. O projeto falha
com uma mensagem explícita se nenhum banco remoto estiver configurado. Localmente,
sem essas variáveis, continua usando SQLite. Para desenvolvimento local, o projeto
também carrega `DATABASE_URL` de um arquivo `.env` na raiz do repositório, que não
deve ser versionado:

```env
DATABASE_URL=postgresql://postgres:<senha-url-encoded>@db.<project-ref>.supabase.co:5432/postgres?sslmode=require
```

O driver `psycopg` já está incluído nas dependências; não é necessário instalar
`psycopg2` nem criar um `main.py` separado para o Django.

Com `STATIC_ROOT` configurado, a Vercel coleta e serve automaticamente os arquivos
estáticos do Django pela CDN.

Para a Vercel, que executa funções serverless, use a URI **Transaction pooler**
copiada em Supabase → **Connect**. O endpoint direto `db.<project-ref>.supabase.co`
usa IPv6 e pode não ser alcançável pela função. Configure a URI do pooler como
`DATABASE_URL` em Vercel → **Project Settings → Environment Variables**; use os
host, usuário e porta fornecidos pelo Supabase, sem versionar a senha no repositório.
No ambiente Vercel, o Django fecha conexões ao fim de cada requisição e desativa
cursores server-side para ser compatível com o pooler.
# DescarteCerto
